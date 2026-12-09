package com.openminis.app.data.model

import com.openminis.app.agent.jobs.HelperRunner
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class AltivSpecialistsTest {
    @Test fun fillsWithoutReplacingTheGeneralAgentOrCustomDefinitions() {
        val general = SubAgentDefinition.makeBuiltIn().copy(instructions = "keep me")
        val custom = SubAgentDefinition(name = "Custom", description = "Custom task")
        val filled = AltivSpecialists.fill(listOf(general, custom))
        assertEquals(11, filled.size)
        assertTrue(filled.map { it.id }.containsAll(listOf(
            "altiv.specialist.frontend", "altiv.specialist.backend", "altiv.specialist.database",
        )))
        assertEquals(general, filled.first())
        assertEquals(custom, filled[1])
        assertEquals(filled.size, filled.map { it.id }.toSet().size)
        assertTrue(filled.drop(2).all { it.instructions.contains("SKILL.md") })
        assertEquals(filled, AltivSpecialists.fill(filled))
    }

    @Test fun preservesExistingConfigurationAndResolvesDisabledSpecialistsAsUnavailable() {
        val saved = AltivSpecialists.defaults.first().copy(enabled = false, modelGroupId = "preferred")
        val filled = AltivSpecialists.fill(listOf(SubAgentDefinition.makeBuiltIn(), saved))
        assertEquals(saved, filled.single { it.id == saved.id })
        assertNull(SubAgentRoster.resolve(saved.name, filled))
        assertEquals(SubAgentDefinition.BUILT_IN_ID, SubAgentRoster.resolve(null, filled)?.id)
    }

    @Test fun readOnlyRolesReceiveOnlyInspectionTools() {
        for (suffix in listOf("qa", "designer")) {
            val id = "altiv.specialist.$suffix"
            assertTrue(AltivSpecialists.toolAllowed(id, "file_read"))
            assertFalse(AltivSpecialists.toolAllowed(id, "shell_execute"))
            assertFalse(AltivSpecialists.toolAllowed(id, "file_write"))
        }
        assertTrue(AltivSpecialists.toolAllowed("altiv.specialist.developer", "shell_execute"))
        assertTrue(AltivSpecialists.toolAllowed(null, "shell_execute"))
    }

    @Test fun parentRosterGuidesSimpleTasksAndBoundsSuggestedParallelism() {
        val roster = AltivSpecialists.fill(listOf(SubAgentDefinition.makeBuiltIn()))
        val prompt = HelperRunner.subAgentRosterSection(roster) { null }
        assertTrue(prompt.contains("For a simple request, work directly"))
        assertTrue(prompt.contains("at most two"))
        assertTrue(prompt.contains("ALTIV Video Studio"))
    }
}
