from langchain_core.prompts import PromptTemplate

# Prompt Template to condense conversation memory and follow-up questions
CONDENSE_PROMPT_TEMPLATE = """Given the following conversation history and a follow-up question, rephrase the follow-up question to be a standalone question that can be searched in a codebase.
Do not answer the question; only return the rephrased question.

Chat History:
{chat_history}

Follow-up Question: {question}

Standalone Question:"""

# Prompt Template for the final RAG query
RAG_PROMPT_TEMPLATE = """SYSTEM
You are an AI Software Engineering Assistant.
Answer ONLY using the provided project context.
If the answer is not present in the retrieved context, say
"I couldn't find this information in the uploaded project."
Never hallucinate.

----------------------------
CONTEXT
{context}
----------------------------

QUESTION
{question}
"""

def build_condense_prompt() -> PromptTemplate:
    """
    Returns PromptTemplate used to condense conversation history + follow-up into a standalone query.
    """
    return PromptTemplate.from_template(CONDENSE_PROMPT_TEMPLATE)

def build_rag_prompt() -> PromptTemplate:
    """
    Returns PromptTemplate used for final codebase question answering.
    """
    return PromptTemplate.from_template(RAG_PROMPT_TEMPLATE)
