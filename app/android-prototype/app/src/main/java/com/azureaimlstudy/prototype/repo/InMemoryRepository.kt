package com.azureaimlstudy.prototype.repo

import com.azureaimlstudy.prototype.model.ContentPatchEnvelope
import com.azureaimlstudy.prototype.model.GlossaryRecord
import com.azureaimlstudy.prototype.model.OptionRecord
import com.azureaimlstudy.prototype.model.PatchApplyResult
import com.azureaimlstudy.prototype.model.PatchEntity
import com.azureaimlstudy.prototype.model.PatchOperation
import com.azureaimlstudy.prototype.model.QuestionRecord
import com.azureaimlstudy.prototype.model.ValidationIssue
import com.azureaimlstudy.prototype.validation.ContentValidator
import kotlinx.serialization.json.booleanOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

class InMemoryRepository(
    seedQuestions: List<QuestionRecord>,
    seedGlossary: List<GlossaryRecord>,
) {
    private val validator = ContentValidator()
    private val questions = seedQuestions.toMutableList()
    private val glossary = seedGlossary.toMutableList()
    private val quarantine = mutableListOf<Pair<ContentPatchEnvelope, List<ValidationIssue>>>()

    fun activeQuestions(): List<QuestionRecord> = questions.filter { it.isActive }

    fun allQuestions(): List<QuestionRecord> = questions.toList()

    fun glossaryTerms(): List<GlossaryRecord> = glossary.toList()

    fun quarantinedPatches(): List<Pair<ContentPatchEnvelope, List<ValidationIssue>>> = quarantine.toList()

    fun applyPatch(envelope: ContentPatchEnvelope): PatchApplyResult {
        val envelopeIssues = validator.validateEnvelope(envelope)
        if (envelopeIssues.isNotEmpty()) {
            quarantine += envelope to envelopeIssues
            return PatchApplyResult(ok = false, errors = envelopeIssues)
        }

        val issues = mutableListOf<ValidationIssue>()
        envelope.changes.forEach { change ->
            when (change.entity) {
                PatchEntity.QUESTION -> {
                    val index = questions.indexOfFirst { it.id == change.id }
                    if (index < 0) {
                        issues += ValidationIssue(
                            code = "QUESTION_NOT_FOUND",
                            entity = change.entity,
                            id = change.id,
                            message = "Question id not found.",
                        )
                        return@forEach
                    }
                    val current = questions[index]
                    when (change.operation) {
                        PatchOperation.REPLACE_STEM -> {
                            val stem = change.payload.jsonObject["stem_text"]?.jsonPrimitive?.content.orEmpty()
                            if (stem.isBlank()) {
                                issues += ValidationIssue(
                                    code = "EMPTY_STEM",
                                    entity = change.entity,
                                    id = change.id,
                                    message = "stem_text must not be empty.",
                                )
                            } else {
                                questions[index] = current.copy(stemText = stem)
                            }
                        }
                        PatchOperation.REPLACE_ANSWER_DETAILS -> {
                            val rationale = change.payload.jsonObject["rationale_text"]?.jsonPrimitive?.content.orEmpty()
                            val rationaleIssues = validator.validateRationaleText(change.id, rationale)
                            if (rationaleIssues.isNotEmpty()) {
                                issues += rationaleIssues
                            } else {
                                questions[index] = current.copy(rationaleText = rationale)
                            }
                        }
                        PatchOperation.SET_ACTIVE -> {
                            val isActive = change.payload.jsonObject["is_active"]?.jsonPrimitive?.booleanOrNull
                            if (isActive == null) {
                                issues += ValidationIssue(
                                    code = "MISSING_ACTIVE_FLAG",
                                    entity = change.entity,
                                    id = change.id,
                                    message = "Payload must include boolean is_active.",
                                )
                            } else {
                                questions[index] = current.copy(isActive = isActive)
                            }
                        }
                    }
                }
                PatchEntity.GLOSSARY_TERM -> {
                    val term = change.id
                    val definition = change.payload.jsonObject["definition"]?.jsonPrimitive?.content.orEmpty()
                    val glossaryIssues = validator.validateGlossaryDefinition(term, definition)
                    if (glossaryIssues.isNotEmpty()) {
                        issues += glossaryIssues
                    } else {
                        val existingIndex = glossary.indexOfFirst { it.term.equals(term, ignoreCase = true) }
                        val updated = GlossaryRecord(term = term, definition = definition, refs = emptyList())
                        if (existingIndex >= 0) {
                            glossary[existingIndex] = updated
                        } else {
                            glossary += updated
                        }
                    }
                }
                PatchEntity.QUESTION_SET -> {
                    if (change.operation == PatchOperation.KEEP_ONLY_ACTIVE) {
                        questions.replaceAll { record ->
                            record.copy(isActive = record.id == change.id)
                        }
                    }
                }
            }
        }

        if (issues.isNotEmpty()) {
            quarantine += envelope to issues
            return PatchApplyResult(ok = false, errors = issues)
        }
        return PatchApplyResult(ok = true)
    }

    companion object {
        fun sample(): InMemoryRepository {
            val seedQuestion = QuestionRecord(
                id = "batch_20260223_06::Q13",
                type = "MultiSelect",
                selectionInstruction = "Select all that apply.",
                subsectionRefs = "3.1.3|3.1.6",
                stemText = "Sample Q13 stem",
                options = listOf(
                    OptionRecord("A", "Pin package versions."),
                    OptionRecord("B", "Use immutable environment versions."),
                    OptionRecord("C", "Store environment definitions in source control."),
                    OptionRecord("D", "Install dependencies manually each run."),
                ),
                correctAnswers = listOf("A", "B", "C"),
                rationaleText = "Correct Answer: A, B, C",
                isActive = true,
            )
            return InMemoryRepository(
                seedQuestions = listOf(seedQuestion),
                seedGlossary = emptyList(),
            )
        }
    }
}
