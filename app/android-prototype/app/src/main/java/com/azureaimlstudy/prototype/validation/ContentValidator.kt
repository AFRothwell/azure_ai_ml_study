package com.azureaimlstudy.prototype.validation

import com.azureaimlstudy.prototype.model.ContentChange
import com.azureaimlstudy.prototype.model.ContentPatchEnvelope
import com.azureaimlstudy.prototype.model.PatchEntity
import com.azureaimlstudy.prototype.model.PatchOperation
import com.azureaimlstudy.prototype.model.ValidationIssue

class ContentValidator {
    private val requiredRationaleMarkers = listOf(
        "Correct Answer:",
        "Why Correct:",
        "Why Others Are Wrong:",
        "Concept Anchor:",
    )

    fun validateEnvelope(envelope: ContentPatchEnvelope): List<ValidationIssue> {
        val issues = mutableListOf<ValidationIssue>()
        if (envelope.schema_version != "content_patch_v1") {
            issues += ValidationIssue(
                code = "BAD_SCHEMA_VERSION",
                entity = "patch",
                id = envelope.patch_id,
                message = "Expected schema_version=content_patch_v1.",
            )
        }
        if (envelope.changes.isEmpty()) {
            issues += ValidationIssue(
                code = "EMPTY_CHANGES",
                entity = "patch",
                id = envelope.patch_id,
                message = "Patch envelope must include at least one change.",
            )
        }
        envelope.changes.forEach { change ->
            issues += validateChange(change)
        }
        return issues
    }

    private fun validateChange(change: ContentChange): List<ValidationIssue> {
        val issues = mutableListOf<ValidationIssue>()
        if (change.id.isBlank()) {
            issues += ValidationIssue(
                code = "MISSING_CHANGE_ID",
                entity = change.entity,
                id = change.id,
                message = "Each change must include a target id.",
            )
        }

        when (change.entity) {
            PatchEntity.QUESTION -> {
                if (
                    change.operation != PatchOperation.REPLACE_ANSWER_DETAILS &&
                    change.operation != PatchOperation.REPLACE_STEM &&
                    change.operation != PatchOperation.SET_ACTIVE
                ) {
                    issues += ValidationIssue(
                        code = "BAD_QUESTION_OPERATION",
                        entity = change.entity,
                        id = change.id,
                        message = "Unsupported question operation: ${change.operation}",
                    )
                }
            }
            PatchEntity.GLOSSARY_TERM -> {
                if (change.operation != PatchOperation.UPSERT_TERM) {
                    issues += ValidationIssue(
                        code = "BAD_GLOSSARY_OPERATION",
                        entity = change.entity,
                        id = change.id,
                        message = "Unsupported glossary operation: ${change.operation}",
                    )
                }
            }
            PatchEntity.QUESTION_SET -> {
                if (change.operation != PatchOperation.KEEP_ONLY_ACTIVE) {
                    issues += ValidationIssue(
                        code = "BAD_SET_OPERATION",
                        entity = change.entity,
                        id = change.id,
                        message = "Unsupported question_set operation: ${change.operation}",
                    )
                }
            }
            else -> {
                issues += ValidationIssue(
                    code = "UNKNOWN_ENTITY",
                    entity = change.entity,
                    id = change.id,
                    message = "Unknown patch entity.",
                )
            }
        }

        return issues
    }

    fun validateRationaleText(questionId: String, rationaleText: String): List<ValidationIssue> {
        val issues = mutableListOf<ValidationIssue>()
        requiredRationaleMarkers.forEach { marker ->
            if (!rationaleText.contains(marker)) {
                issues += ValidationIssue(
                    code = "MISSING_RATIONALE_SECTION",
                    entity = "question",
                    id = questionId,
                    message = "Missing section marker: $marker",
                )
            }
        }
        return issues
    }

    fun validateGlossaryDefinition(term: String, definition: String): List<ValidationIssue> {
        val issues = mutableListOf<ValidationIssue>()
        if (!definition.contains("## Shorthand")) {
            issues += ValidationIssue(
                code = "MISSING_SHORTHAND_SECTION",
                entity = "glossary_term",
                id = term,
                message = "Glossary term must include ## Shorthand section.",
            )
        }
        if (!definition.contains("## Longhand")) {
            issues += ValidationIssue(
                code = "MISSING_LONGHAND_SECTION",
                entity = "glossary_term",
                id = term,
                message = "Glossary term must include ## Longhand section.",
            )
        }
        return issues
    }
}
