package com.azureaimlstudy.prototype

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import com.azureaimlstudy.prototype.repo.InMemoryRepository
import com.azureaimlstudy.prototype.ui.QuestionScreen

class MainActivity : ComponentActivity() {
    private val repository = InMemoryRepository.sample()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        setContent {
            MaterialTheme {
                var activeQuestions by mutableStateOf(repository.activeQuestions())
                val current = activeQuestions.firstOrNull()

                if (current == null) {
                    Text("No active questions available. Use browser controls to reactivate one.")
                } else {
                    QuestionScreen(
                        question = current,
                        onMarkInactive = {
                            val patchJson = """
                                {
                                  "schema_version": "content_patch_v1",
                                  "patch_id": "sample_deactivate_q13",
                                  "changes": [
                                    {
                                      "entity": "question",
                                      "operation": "set_active",
                                      "id": "${current.id}",
                                      "payload": { "is_active": false }
                                    }
                                  ]
                                }
                            """.trimIndent()

                            // Demonstrates how patch-based edits can happen on-device.
                            val parser = kotlinx.serialization.json.Json { ignoreUnknownKeys = true }
                            val envelope = parser.decodeFromString(
                                com.azureaimlstudy.prototype.model.ContentPatchEnvelope.serializer(),
                                patchJson,
                            )
                            repository.applyPatch(envelope)
                            activeQuestions = repository.activeQuestions()
                        },
                    )
                }
            }
        }
    }
}
