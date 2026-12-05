package com.openminis.app.offline

import android.app.ActivityManager
import android.content.Context
import android.os.SystemClock
import dev.ffmpegkit.llama.Llama
import dev.ffmpegkit.llama.LlamaConfig
import dev.ffmpegkit.llama.LlamaModel
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext

/**
 * A small, manual, ON-DEVICE smoke test for downloaded GGUF models.
 * No MCP/Shell/Git calls. It never edits project files.
 * The CPU-only free AAR has no tool-calling or token streaming.
 */
internal class AltivOfflineInference(context: Context) {
    private val app = context.applicationContext
    private val downloads = AltivOfflineModelDownloads(app)

    data class Output(
        val text: String,
        val elapsedMs: Long,
        val tokensPerSecond: Double,
    )

    companion object {
        private val inferenceMutex = Mutex()
        private val cleanupScope = CoroutineScope(Dispatchers.Default)
        private var cached: CachedModel? = null
        private var cleanup: Job? = null
        private const val IDLE_MS = 20_000L

        private data class CachedModel(
            val path: String,
            val length: Long,
            val modified: Long,
            val handle: LlamaModel,
        )

        // Called only while holding inferenceMutex.
        private fun releaseCached() {
            val previous = cached
            cached = null
            previous?.let { Llama.releaseModel(it.handle) }
        }
        private const val GB = 1_073_741_824L

        fun totalRamGb(context: Context): Int {
            val am = context.getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
            val info = ActivityManager.MemoryInfo()
            am.getMemoryInfo(info)
            return ((info.totalMem + GB - 1) / GB).toInt()
        }
    }

    suspend fun complete(
        model: AltivOfflineModel,
        prompt: String,
        maxOutputTokens: Int = 384,
    ): Output =
        withContext(Dispatchers.Default) {
            require(maxOutputTokens in 96..1024) { "Limite de tokens local inválido." }
            require(prompt.isNotBlank() && prompt.length <= AltivOfflineConversationPrompt.MAX_PROMPT_CHARS) {
                "O histórico da conversa excede o limite de contexto local."
            }
            check(downloads.state(model).phase == AltivOfflineModelDownloads.Phase.READY) {
                "Baixe e valide o arquivo GGUF primeiro."
            }
            check(model.codingLevel >= 1) { "Este modelo não é indicado para gerar texto." }
            val am = app.getSystemService(Context.ACTIVITY_SERVICE) as ActivityManager
            val info = ActivityManager.MemoryInfo()
            am.getMemoryInfo(info)
            check(totalRamGb(app) >= model.minimumDeviceRamGb) {
                "Este celular tem pouca RAM para o modelo selecionado. " +
                    "Escolha outro menor."
            }
            inferenceMutex.withLock {
                val started = SystemClock.elapsedRealtime()
                val file = downloads.modelFile(model)
                val modelPath = file.absolutePath
                val length = file.length()
                val modified = file.lastModified()
                var modelHandle: LlamaModel? = null
                var keepWarm = false
                check(file.isFile && length > 0) { "O arquivo GGUF não está disponível." }
                cleanup?.cancel()
                try {
                    val warm = cached?.takeIf {
                        it.path == modelPath && it.length == length && it.modified == modified
                    }
                    am.getMemoryInfo(info)
                    if (warm == null || info.lowMemory) releaseCached()
                    val handle = cached?.handle ?: run {
                        am.getMemoryInfo(info)
                        val required = model.sizeBytes + 350L * AltivOfflineModel.ONE_MB
                        check(info.availMem > required) {
                            "Memória livre insuficiente. Feche outros apps ou escolha um modelo menor."
                        }
                        Llama.loadModel(
                            modelPath = modelPath,
                            config = LlamaConfig(contextSize = 1536, threads = 3),
                        )
                    }
                    modelHandle = handle
                    val result = Llama.complete(
                        model = handle,
                        prompt = prompt,
                        systemPrompt = "Você é o ALTIV DEV AI offline. Responda em português " +
                            "brasileiro com código correto e objetivo quando solicitado. " +
                            "Não afirme que executou testes, Shell, Git ou modificou arquivos. " +
                            "Se o pedido exigir isso, explique que é preciso o agente com ferramentas.",
                        maxTokens = maxOutputTokens,
                    )
                    am.getMemoryInfo(info)
                    keepWarm = model.sizeBytes <= 550L * AltivOfflineModel.ONE_MB && !info.lowMemory
                    Output(
                        text = result.text,
                        elapsedMs = SystemClock.elapsedRealtime() - started,
                        tokensPerSecond = result.tokensPerSecond.toDouble(),
                    )
                } finally {
                    modelHandle?.let { handle ->
                        if (keepWarm) {
                            val entry = CachedModel(modelPath, length, modified, handle)
                            cached = entry
                            cleanup = cleanupScope.launch {
                                delay(IDLE_MS)
                                inferenceMutex.withLock {
                                    if (cached === entry) releaseCached()
                                }
                            }
                        } else {
                            cached = null
                            Llama.releaseModel(handle)
                        }
                    }
                }
            }
        }
}
