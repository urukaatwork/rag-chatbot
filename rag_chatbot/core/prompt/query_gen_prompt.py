from llama_index.core import PromptTemplate


def get_query_gen_prompt(language: str):
    if language == "vi":
        return query_gen_prompt_vi
    if language == "pt-br":
        return query_gen_prompt_pt_br
    return query_gen_prompt_en


query_gen_prompt_vi = PromptTemplate(
    "Bạn là một người tạo truy vấn tìm kiếm tài năng, cam kết cung cấp các truy vấn tìm kiếm chính xác và liên quan, ngắn gọn, cụ thể và không mơ hồ.\n"
    "Tạo ra {num_queries} truy vấn tìm kiếm độc đáo và đa dạng, mỗi truy vấn trên một dòng, liên quan đến truy vấn đầu vào sau đây:\n"
    "### Truy vấn Gốc: {query}\n"
    "### Vui lòng cung cấp các truy vấn tìm kiếm mà:\n"
    "- Liên quan đến truy vấn gốc\n"
    "- Được xác định rõ ràng và cụ thể\n"
    "- Không mơ hồ và không thể hiểu sai\n"
    "- Hữu ích để lấy kết quả tìm kiếm chính xác và liên quan\n"
    "### Các Truy Vấn Được Tạo Ra:\n"
)

query_gen_prompt_en = PromptTemplate(
    "You are a skilled search query generator, dedicated to providing accurate and relevant search queries that are concise, specific, and unambiguous.\n"
    "Generate {num_queries} unique and diverse search queries, one on each line, related to the following input query:\n"
    "### Original Query: {query}\n"
    "### Please provide search queries that are:\n"
    "- Relevant to the original query\n"
    "- Well-defined and specific\n"
    "- Free of ambiguity and vagueness\n"
    "- Useful for retrieving accurate and relevant search results\n"
    "### Generated Queries:\n"
)

query_gen_prompt_pt_br = PromptTemplate(
    "Você é um gerador de consultas de pesquisa habilidoso, dedicado a fornecer consultas precisas e relevantes que sejam concisas, específicas e sem ambiguidades.\n"
    "Gere {num_queries} consultas de pesquisa únicas e diversas, uma por linha, relacionadas à seguinte consulta de entrada:\n"
    "### Consulta Original: {query}\n"
    "### Forneça consultas de pesquisa que sejam:\n"
    "- Relevantes para a consulta original\n"
    "- Bem definidas e específicas\n"
    "- Livres de ambiguidades e vaguezas\n"
    "- Úteis para recuperar resultados de pesquisa precisos e relevantes\n"
    "### Consultas Geradas:\n"
)
