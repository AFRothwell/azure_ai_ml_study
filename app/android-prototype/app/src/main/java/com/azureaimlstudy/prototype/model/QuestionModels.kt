package com.azureaimlstudy.prototype.model

data class QuestionRecord(
    val id: String,
    val type: String,
    val selectionInstruction: String,
    val subsectionRefs: String,
    val stemText: String,
    val options: List<OptionRecord>,
    val correctAnswers: List<String>,
    val rationaleText: String,
    val isActive: Boolean = true,
    val archivedUtc: String? = null,
    val archiveReason: String? = null,
)

data class OptionRecord(
    val label: String,
    val text: String,
)

data class GlossaryRecord(
    val term: String,
    val definition: String,
    val refs: List<String>,
)

data class ValidationIssue(
    val code: String,
    val entity: String,
    val id: String,
    val message: String,
)

data class PatchApplyResult(
    val ok: Boolean,
    val errors: List<ValidationIssue> = emptyList(),
)
