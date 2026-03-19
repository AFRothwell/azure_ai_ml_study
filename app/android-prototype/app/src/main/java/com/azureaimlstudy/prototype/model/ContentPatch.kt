package com.azureaimlstudy.prototype.model

import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonElement

@Serializable
data class ContentPatchEnvelope(
    val schema_version: String,
    val patch_id: String,
    val author: String? = null,
    val created_utc: String? = null,
    val changes: List<ContentChange>,
)

@Serializable
data class ContentChange(
    val entity: String,
    val operation: String,
    val id: String,
    val payload: JsonElement,
)

object PatchEntity {
    const val QUESTION = "question"
    const val GLOSSARY_TERM = "glossary_term"
    const val QUESTION_SET = "question_set"
}

object PatchOperation {
    const val REPLACE_ANSWER_DETAILS = "replace_answer_details"
    const val REPLACE_STEM = "replace_stem"
    const val SET_ACTIVE = "set_active"
    const val UPSERT_TERM = "upsert_term"
    const val KEEP_ONLY_ACTIVE = "keep_only_active"
}
