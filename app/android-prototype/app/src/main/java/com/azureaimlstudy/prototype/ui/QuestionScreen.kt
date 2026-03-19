package com.azureaimlstudy.prototype.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.azureaimlstudy.prototype.model.QuestionRecord

@Composable
fun QuestionScreen(
    question: QuestionRecord,
    onMarkInactive: () -> Unit,
) {
    val sections = parseRationaleSections(question.rationaleText)

    Column(
        modifier = Modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        Text(text = "Question ID: ${question.id}", style = MaterialTheme.typography.labelMedium)
        Text(text = "Refs: ${question.subsectionRefs}", style = MaterialTheme.typography.labelMedium)

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(modifier = Modifier.padding(14.dp)) {
                Text(
                    text = "Question",
                    style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.SemiBold,
                )
                Spacer(modifier = Modifier.height(8.dp))

                // Keep paragraph spacing for portrait readability.
                question.stemText
                    .split("\n\n")
                    .filter { it.isNotBlank() }
                    .forEach { paragraph ->
                        Text(text = paragraph.trim(), style = MaterialTheme.typography.bodyLarge)
                        Spacer(modifier = Modifier.height(10.dp))
                    }
            }
        }

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(modifier = Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text(text = question.selectionInstruction, style = MaterialTheme.typography.bodyMedium)
                question.options.forEach { option ->
                    Text(text = "${option.label}. ${option.text}", style = MaterialTheme.typography.bodyMedium)
                }
            }
        }

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(modifier = Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Text(
                    text = "Answer Details",
                    style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.SemiBold,
                )
                sections.forEach { section ->
                    Text(text = section.first, fontWeight = FontWeight.SemiBold)
                    Text(text = section.second, style = MaterialTheme.typography.bodyMedium)
                }
            }
        }

        Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            Button(onClick = onMarkInactive, modifier = Modifier.fillMaxWidth()) {
                Text("Mark Inactive")
            }
        }
    }
}

private fun parseRationaleSections(rationaleText: String): List<Pair<String, String>> {
    val markerRegex = Regex(
        "(?is)(Correct Answer|Why Correct|Why Others Are Wrong|Concept Anchor)\\s*:\\s*(.*?)(?=(?:\\n\\s*(?:Correct Answer|Why Correct|Why Others Are Wrong|Concept Anchor)\\s*:)|\\z)"
    )
    val sections = markerRegex.findAll(rationaleText).map {
        it.groupValues[1] to it.groupValues[2].trim()
    }.toList()
    return sections.ifEmpty { listOf("Details" to rationaleText.trim()) }
}
