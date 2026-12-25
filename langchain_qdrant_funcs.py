"""مولّد تلقائياً — مكتبة langchain_qdrant لـ APL.

مكتبة langchain_qdrant للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_qdrant، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_QDRANT_FUNCS = {
    "مكتبة_سبارس_يمبيدينجس_سبارس_فيكتور": "langchain_qdrant.sparse_embeddings.SparseVector",
    "مكتبة_سبارس_يمبيدينجس_سبارس_يمبيدينجس": "langchain_qdrant.sparse_embeddings.SparseEmbeddings",
    "مكتبة_سبارس_يمبيدينجس_سبارس_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_qdrant.sparse_embeddings.SparseEmbeddings.aembed_documents",
    "مكتبة_سبارس_يمبيدينجس_سبارس_يمبيدينجس_ايمبيد_كويري": "langchain_qdrant.sparse_embeddings.SparseEmbeddings.aembed_query",
    "مكتبة_سبارس_يمبيدينجس_سبارس_يمبيدينجس_يمبيد_دوكومينتس": "langchain_qdrant.sparse_embeddings.SparseEmbeddings.embed_documents",
    "مكتبة_سبارس_يمبيدينجس_سبارس_يمبيدينجس_يمبيد_كويري": "langchain_qdrant.sparse_embeddings.SparseEmbeddings.embed_query",
    "مكتبة_فاستيمبيد_سبارس_فاست_يمبيد_سبارس": "langchain_qdrant.fastembed_sparse.FastEmbedSparse",
    "مكتبة_فاستيمبيد_سبارس_فاست_يمبيد_سبارس_يمبيد_دوكومينتس": "langchain_qdrant.fastembed_sparse.FastEmbedSparse.embed_documents",
    "مكتبة_فاستيمبيد_سبارس_فاست_يمبيد_سبارس_يمبيد_كويري": "langchain_qdrant.fastembed_sparse.FastEmbedSparse.embed_query",
    "مكتبة_فيكتورستوريس_تزامن_استدعاء_فالباك": "langchain_qdrant.vectorstores.sync_call_fallback",
    "مكتبة_فيكتورستوريس_قدرانت": "langchain_qdrant.vectorstores.Qdrant",
    "مكتبة_فيكتورستوريس_قدرانت_أضف_تيكستس": "langchain_qdrant.vectorstores.Qdrant.add_texts",
    "مكتبة_فيكتورستوريس_قدرانت_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_qdrant.vectorstores.Qdrant.max_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_قدرانت_أقصى_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.max_marginal_relevance_search_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_أقصى_مارجينال_ريليفانك_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.max_marginal_relevance_search_with_score_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_احذف": "langchain_qdrant.vectorstores.Qdrant.delete",
    "مكتبة_فيكتورستوريس_قدرانت_اد_تيكستس": "langchain_qdrant.vectorstores.Qdrant.aadd_texts",
    "مكتبة_فيكتورستوريس_قدرانت_اديليت": "langchain_qdrant.vectorstores.Qdrant.adelete",
    "مكتبة_فيكتورستوريس_قدرانت_استثناء": "langchain_qdrant.vectorstores.QdrantException",
    "مكتبة_فيكتورستوريس_قدرانت_اسيميلاريتي_سيرتش": "langchain_qdrant.vectorstores.Qdrant.asimilarity_search",
    "مكتبة_فيكتورستوريس_قدرانت_اسيميلاريتي_سيرتش_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.asimilarity_search_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_اسيميلاريتي_سيرتش_ويث_سكور": "langchain_qdrant.vectorstores.Qdrant.asimilarity_search_with_score",
    "مكتبة_فيكتورستوريس_قدرانت_اسيميلاريتي_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.asimilarity_search_with_score_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_افروم_تيكستس": "langchain_qdrant.vectorstores.Qdrant.afrom_texts",
    "مكتبة_فيكتورستوريس_قدرانت_اكونستروكت_ينستانك": "langchain_qdrant.vectorstores.Qdrant.aconstruct_instance",
    "مكتبة_فيكتورستوريس_قدرانت_اماكس_مارجينال_ريليفانك_سيرتش": "langchain_qdrant.vectorstores.Qdrant.amax_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_قدرانت_اماكس_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.amax_marginal_relevance_search_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_اماكس_مارجينال_ريليفانك_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.amax_marginal_relevance_search_with_score_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_سيميلاريتي_سيرتش": "langchain_qdrant.vectorstores.Qdrant.similarity_search",
    "مكتبة_فيكتورستوريس_قدرانت_سيميلاريتي_سيرتش_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.similarity_search_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_سيميلاريتي_سيرتش_ويث_سكور": "langchain_qdrant.vectorstores.Qdrant.similarity_search_with_score",
    "مكتبة_فيكتورستوريس_قدرانت_سيميلاريتي_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_qdrant.vectorstores.Qdrant.similarity_search_with_score_by_vector",
    "مكتبة_فيكتورستوريس_قدرانت_فروم_تيكستس": "langchain_qdrant.vectorstores.Qdrant.from_texts",
    "مكتبة_فيكتورستوريس_قدرانت_فروم_يكسيستينج_كوليكتيون": "langchain_qdrant.vectorstores.Qdrant.from_existing_collection",
    "مكتبة_فيكتورستوريس_قدرانت_كونستروكت_ينستانك": "langchain_qdrant.vectorstores.Qdrant.construct_instance",
    "مكتبة_قدرانت_ريتريفال_نمط": "langchain_qdrant.qdrant.RetrievalMode",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور": "langchain_qdrant.qdrant.QdrantVectorStore",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_أضف_تيكستس": "langchain_qdrant.qdrant.QdrantVectorStore.add_texts",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_qdrant.qdrant.QdrantVectorStore.max_marginal_relevance_search",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_qdrant.qdrant.QdrantVectorStore.max_marginal_relevance_search_by_vector",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_qdrant.qdrant.QdrantVectorStore.max_marginal_relevance_search_with_score_by_vector",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_احذف": "langchain_qdrant.qdrant.QdrantVectorStore.delete",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_جلب_حسب_يدس": "langchain_qdrant.qdrant.QdrantVectorStore.get_by_ids",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_خطأ": "langchain_qdrant.qdrant.QdrantVectorStoreError",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_سيميلاريتي_سيرتش": "langchain_qdrant.qdrant.QdrantVectorStore.similarity_search",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_سيميلاريتي_سيرتش_حسب_فيكتور": "langchain_qdrant.qdrant.QdrantVectorStore.similarity_search_by_vector",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور": "langchain_qdrant.qdrant.QdrantVectorStore.similarity_search_with_score",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_qdrant.qdrant.QdrantVectorStore.similarity_search_with_score_by_vector",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_فروم_تيكستس": "langchain_qdrant.qdrant.QdrantVectorStore.from_texts",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_فروم_يكسيستينج_كوليكتيون": "langchain_qdrant.qdrant.QdrantVectorStore.from_existing_collection",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_كونستروكت_ينستانك": "langchain_qdrant.qdrant.QdrantVectorStore.construct_instance",
}

LANGCHAIN_QDRANT_CONSTS = {
    "مكتبة_فاستيمبيد_سبارس_TYPE_تشيكينج": "langchain_qdrant.fastembed_sparse.TYPE_CHECKING",
    "مكتبة_فيكتورستوريس_TYPE_تشيكينج": "langchain_qdrant.vectorstores.TYPE_CHECKING",
    "مكتبة_فيكتورستوريس_قدرانت_كونتينت_KEY": "langchain_qdrant.vectorstores.Qdrant.CONTENT_KEY",
    "مكتبة_فيكتورستوريس_قدرانت_ميتاداتا_KEY": "langchain_qdrant.vectorstores.Qdrant.METADATA_KEY",
    "مكتبة_قدرانت_TYPE_تشيكينج": "langchain_qdrant.qdrant.TYPE_CHECKING",
    "مكتبة_قدرانت_ريتريفال_نمط_DENSE": "langchain_qdrant.qdrant.RetrievalMode.DENSE",
    "مكتبة_قدرانت_ريتريفال_نمط_سبارس": "langchain_qdrant.qdrant.RetrievalMode.SPARSE",
    "مكتبة_قدرانت_ريتريفال_نمط_هيبريد": "langchain_qdrant.qdrant.RetrievalMode.HYBRID",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_سبارس_فيكتور_NAME": "langchain_qdrant.qdrant.QdrantVectorStore.SPARSE_VECTOR_NAME",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_فيكتور_NAME": "langchain_qdrant.qdrant.QdrantVectorStore.VECTOR_NAME",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_كونتينت_KEY": "langchain_qdrant.qdrant.QdrantVectorStore.CONTENT_KEY",
    "مكتبة_قدرانت_قدرانت_فيكتور_ستور_ميتاداتا_KEY": "langchain_qdrant.qdrant.QdrantVectorStore.METADATA_KEY",
}

IMPORT_MODULES = ['langchain_qdrant', 'langchain_qdrant.fastembed_sparse', 'langchain_qdrant.qdrant', 'langchain_qdrant.sparse_embeddings', 'langchain_qdrant.vectorstores']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_qdrant)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_QDRANT_HELP = [
    "# langchain_qdrant - مكتبة langchain_qdrant للغة APL",
]

_LANGCHAIN_QDRANT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_qdrant_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_QDRANT_CONSTS:
        return LANGCHAIN_QDRANT_CONSTS[word]
    if word in LANGCHAIN_QDRANT_FUNCS:
        return LANGCHAIN_QDRANT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_QDRANT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_QDRANT_TOKEN.sub(_langchain_qdrant_replace, text)
