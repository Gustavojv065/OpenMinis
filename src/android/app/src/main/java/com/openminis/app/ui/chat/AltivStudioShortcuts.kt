package com.openminis.app.ui.chat

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.material3.AssistChip
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import com.openminis.app.R

@Composable
internal fun AltivStudioShortcuts(onPrompt: (String) -> Unit, onOpenAgentTeam: () -> Unit) {
    LazyRow(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(horizontal = 4.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
    ) {
        item { StudioPromptChip(R.string.studio_website, R.string.studio_prompt_website, onPrompt) }
        item { StudioPromptChip(R.string.studio_app, R.string.studio_prompt_app, onPrompt) }
        item { StudioPromptChip(R.string.studio_video, R.string.studio_prompt_video, onPrompt) }
        item { StudioPromptChip(R.string.studio_image, R.string.studio_prompt_image, onPrompt) }
        item { StudioPromptChip(R.string.studio_github, R.string.studio_prompt_github, onPrompt) }
        item {
            AssistChip(onClick = onOpenAgentTeam, label = { Text(stringResource(R.string.studio_agents)) })
        }
        item { StudioPromptChip(R.string.studio_documents, R.string.studio_prompt_documents, onPrompt) }
        item { StudioPromptChip(R.string.studio_personal, R.string.studio_prompt_personal, onPrompt) }
    }
}

@Composable
private fun StudioPromptChip(labelId: Int, promptId: Int, onPrompt: (String) -> Unit) {
    val prompt = stringResource(promptId)
    AssistChip(onClick = { onPrompt(prompt) }, label = { Text(stringResource(labelId)) })
}
