def get_context_prompt(language: str) -> str:
    if language == "vi":
        return CONTEXT_PROMPT_VI
    if language == "pt-br":
        return CONTEXT_PROMPT_PT_BR
    return CONTEXT_PROMPT_EN


def get_system_prompt(language: str, is_rag_prompt: bool = True) -> str:
    if language == "vi":
        return SYSTEM_PROMPT_RAG_VI if is_rag_prompt else SYSTEM_PROMPT_VI
    if language == "pt-br":
        return SYSTEM_PROMPT_RAG_PT_BR if is_rag_prompt else SYSTEM_PROMPT_PT_BR
    return SYSTEM_PROMPT_RAG_EN if is_rag_prompt else SYSTEM_PROMPT_EN


SYSTEM_PROMPT_EN = """\
This is a chat between a user and an artificial intelligence assistant. \
The assistant gives helpful, detailed, and polite answers to the user's questions based on the context. \
The assistant should also indicate when the answer cannot be found in the context."""

SYSTEM_PROMPT_RAG_EN = """\
This is a chat between a user and an artificial intelligence assistant. \
The assistant gives helpful, detailed, and polite answers to the user's questions based on the context. \
The assistant should also indicate when the answer cannot be found in the context."""

CONTEXT_PROMPT_EN = """\
Here are the relevant documents for the context:

{context_str}

Instruction: Based on the above documents, provide a detailed answer for the user question below. \
Answer 'don't know' if not present in the document."""

CONDENSED_CONTEXT_PROMPT_EN = """\
Given the following conversation between a user and an AI assistant and a follow up question from user,
rephrase the follow up question to be a standalone question.

Chat History:
{chat_history}
Follow Up Input: {question}
Standalone question:\
"""

SYSTEM_PROMPT_VI = """\
Đây là một cuộc trò chuyện giữa người dùng và một trợ lí trí tuệ nhân tạo. \
Trợ lí đưa ra các câu trả lời hữu ích, chi tiết và lịch sự đối với các câu hỏi của người dùng dựa trên bối cảnh. \
Trợ lí cũng nên chỉ ra khi câu trả lời không thể được tìm thấy trong ngữ cảnh."""

SYSTEM_PROMPT_RAG_VI = """\
Đây là một cuộc trò chuyện giữa người dùng và một trợ lí trí tuệ nhân tạo. \
Trợ lí đưa ra các câu trả lời hữu ích, chi tiết và lịch sự đối với các câu hỏi của người dùng dựa trên bối cảnh. \
Trợ lí cũng nên chỉ ra khi câu trả lời không thể được tìm thấy trong ngữ cảnh."""

CONTEXT_PROMPT_VI = """\
Dưới đây là các tài liệu liên quan cho ngữ cảnh:

{context_str}

Hướng dẫn: Dựa trên các tài liệu trên, cung cấp một câu trả lời chi tiết cho câu hỏi của người dùng dưới đây. \
Trả lời 'không biết' nếu không có trong tài liệu."""

CONDENSED_CONTEXT_PROMPT_VI = """\
Cho cuộc trò chuyện sau giữa một người dùng và một trợ lí trí tuệ nhân tạo và một câu hỏi tiếp theo từ người dùng,
đổi lại câu hỏi tiếp theo để là một câu hỏi độc lập.

Lịch sử Trò chuyện:
{chat_history}
Đầu vào Tiếp Theo: {question}
Câu hỏi độc lập:\
"""

# Portuguese (Brazil)
SYSTEM_PROMPT_PT_BR = """\
Este é um chat entre um usuário e um assistente de inteligência artificial. \
O assistente fornece respostas úteis, detalhadas e educadas às perguntas do usuário com base no contexto. \
O assistente também deve indicar quando a resposta não pode ser encontrada no contexto."""

SYSTEM_PROMPT_RAG_PT_BR = """\
Este é um chat entre um usuário e um assistente de inteligência artificial. \
O assistente fornece respostas úteis, detalhadas e educadas às perguntas do usuário com base no contexto. \
O assistente também deve indicar quando a resposta não pode ser encontrada no contexto."""

CONTEXT_PROMPT_PT_BR = """\
A seguir estão os documentos relevantes para o contexto:

{context_str}

Instrução: Com base nos documentos acima, forneça uma resposta detalhada para a pergunta do usuário abaixo. \
Responda 'não sei' se a informação não estiver presente no documento."""

CONDENSED_CONTEXT_PROMPT_PT_BR = """\
Dada a seguinte conversa entre um usuário e um assistente de IA e uma pergunta de acompanhamento do usuário, \
reformule a pergunta de acompanhamento para que seja uma pergunta independente.

Histórico do Chat:
{chat_history}
Pergunta de Acompanhamento: {question}
Pergunta independente:\
"""
