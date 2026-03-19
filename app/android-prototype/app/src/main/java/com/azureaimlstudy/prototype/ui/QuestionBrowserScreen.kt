package com.azureaimlstudy.prototype.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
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
fun QuestionBrowserScreen(
    questions: List<QuestionRecord>,
    onOpen: (QuestionRecord) -> Unit,
    onToggleActive: (QuestionRecord) -> Unit,
) {
    Column(modifier = Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Text(
            text = "Question Browser",
            style = MaterialTheme.typography.titleLarge,
            fontWeight = FontWeight.SemiBold,
        )
        Text(
            text = "Total: ${questions.size} | Active: ${questions.count { it.isActive }} | Inactive: ${questions.count { !it.isActive }}",
            style = MaterialTheme.typography.bodyMedium,
        )

        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            items(questions) { question ->
                Card(modifier = Modifier.fillMaxWidth()) {
                    Column(modifier = Modifier.padding(10.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Text(text = question.id, fontWeight = FontWeight.Medium)
                        Text(text = "Type: ${question.type} | Refs: ${question.subsectionRefs}")
                        Text(text = "Status: ${if (question.isActive) "Active" else "Inactive"}")
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            Button(onClick = { onOpen(question) }) {
                                Text("Open")
                            }
                            Button(onClick = { onToggleActive(question) }) {
                                Text(if (question.isActive) "Mark Inactive" else "Mark Active")
                            }
                        }
                    }
                }
            }
        }
    }
}
