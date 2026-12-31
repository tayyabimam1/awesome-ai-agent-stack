## RAG & Retrieval

<p><a href="../README.md#contents">← All categories</a> · <a href="https://tayyabimam1.github.io/awesome-ai-agent-stack/rag-retrieval.html">Browse ranked by stars</a></p>

*Vector databases, search engines, embeddings and the frameworks that ground answers in your own data.*

**Vector databases**

- [chroma-core/chroma](https://github.com/chroma-core/chroma) - Embedded, zero-config vector store; the right default for prototypes.
- [qdrant/qdrant](https://github.com/qdrant/qdrant) - Rust vector database with filtering and hybrid search; production-ready.
- [pgvector/pgvector](https://github.com/pgvector/pgvector) - Vector similarity search inside Postgres; skip a new database if you already run Postgres.
- [lancedb/lancedb](https://github.com/lancedb/lancedb) - Serverless, file-based vector database on Lance columnar format.
- [milvus-io/milvus](https://github.com/milvus-io/milvus) - Distributed vector database for billion-scale workloads.
- [weaviate/weaviate](https://github.com/weaviate/weaviate) - Vector database with built-in vectorizers and hybrid search.
- [alibaba/zvec](https://github.com/alibaba/zvec) - A lightweight, lightning-fast, in-process vector database.
- [VexDB-THU/VexDB-Lite](https://github.com/VexDB-THU/VexDB-Lite) - A cross-platform vector database integrable into existing applications.
- [vearch/vearch](https://github.com/vearch/vearch) - Distributed vector search for AI-native applications.
- [vdaas/vald](https://github.com/vdaas/vald) - Vald: a highly scalable distributed vector search engine.
- [dingodb/dingo](https://github.com/dingodb/dingo) - A multi-modal vector database supporting upserts and vector queries.
- [philippgille/chromem-go](https://github.com/philippgille/chromem-go) - Embeddable vector database for Go with a Chroma-like interface.
- [oceanbase/seekdb](https://github.com/oceanbase/seekdb) - The AI-native search database for agent storage, unifying vector search.
- [Stevenic/vectra](https://github.com/Stevenic/vectra) - Local vector database for Node.js, Pinecone-like but file-based.
- [epsilla-cloud/vectordb](https://github.com/epsilla-cloud/vectordb) - A high-performance vector database leveraging parallel graph computing.
- [sdan/vlite](https://github.com/sdan/vlite) - A fast vector database built in numpy.
- [Semafind/semadb](https://github.com/Semafind/semadb) - No-fuss multi-index hybrid vector database and search engine.
- [nuclia/nucliadb](https://github.com/nuclia/nucliadb) - NucliaDB, the AI search database for RAG.
- [infiniflow/infinity](https://github.com/infiniflow/infinity) - AI-native database for LLM applications with vector and full-text search.
- [objectbox/objectbox-java](https://github.com/objectbox/objectbox-java) - On-device database for Android and JVM with vector search.
- [asg017/sqlite-vec](https://github.com/asg017/sqlite-vec) - SQLite extension that adds vector search and runs anywhere SQLite does.
- [timescale/pgvectorscale](https://github.com/timescale/pgvectorscale) - Postgres extension adding DiskANN vector search to complement pgvector.
- [supervc-stack/VectorChord](https://github.com/supervc-stack/VectorChord) - Disk-friendly vector search extension for Postgres, successor to pgvecto.rs.
- [tjmlabs/ColiVara](https://github.com/tjmlabs/ColiVara) - Stores, searches, and retrieves documents by visual embedding using vision models instead of text chunking.
- [qdrant/qdrant-client](https://github.com/qdrant/qdrant-client) - Python client library for interacting with the Qdrant vector search engine.
- [StarlightSearch/EmbedAnything](https://github.com/StarlightSearch/EmbedAnything) - Rust-based vector database and RAG inference engine for ingestion, indexing, and retrieval.
- [kividbio/kividb](https://github.com/kividbio/kividb) - High-performance Redis alternative with built-in full-text and vector search.

**Vector search libraries**

- [eminsk/nanovector](https://github.com/eminsk/nanovector) - The SQLite of vector search and episodic memory for AI agents in ~120KB.
- [facebookresearch/faiss](https://github.com/facebookresearch/faiss) - A library for efficient similarity search and clustering of dense vectors.
- [unum-cloud/USearch](https://github.com/unum-cloud/USearch) - Fast open-source search and clustering engine for vectors and more.
- [nmslib/hnswlib](https://github.com/nmslib/hnswlib) - Header-only C++/Python library for fast approximate nearest neighbors.
- [microsoft/DiskANN](https://github.com/microsoft/DiskANN) - Vector indexing library for fast, fresh, and filtered search at scale.
- [sqliteai/sqlite-vector](https://github.com/sqliteai/sqlite-vector) - SQLite-Vector: cross-platform, ultra-efficient SQLite extension.
- [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) - Storage-efficient vector index for running RAG over personal data on a laptop.
- [RyanCodrai/turbovec](https://github.com/RyanCodrai/turbovec) - Rust vector index with Python bindings built on TurboQuant compression.
- [microsoft/SPTAG](https://github.com/microsoft/SPTAG) - Distributed approximate nearest neighbor search library for large-scale vector search.
- [hora-search/hora](https://github.com/hora-search/hora) - Approximate nearest neighbor search algorithm library written in Rust.
- [yoanbernabeu/grepai](https://github.com/yoanbernabeu/grepai) - Local semantic search and call-graph tool for AI agents, written in C.
- [datastax/jvector](https://github.com/datastax/jvector) - Embedded vector search library for Java with approximate nearest-neighbor indexes.
- [spotify/voyager](https://github.com/spotify/voyager) - Approximate nearest-neighbor search library for Python and Java.
- [Ryandonofrio3/osgrep](https://github.com/Ryandonofrio3/osgrep) - Semantic search library for AI agents using embeddings and ColBERT.

**Search engines**

- [quickwit-oss/tantivy](https://github.com/quickwit-oss/tantivy) - Full-text search engine library in Rust.
- [elastic/elasticsearch](https://github.com/elastic/elasticsearch) - Distributed search and analytics engine.
- [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) - Search and analytics suite, Apache 2.0 fork.
- [apache/solr](https://github.com/apache/solr) - Enterprise full-text search platform.
- [searxng/searxng](https://github.com/searxng/searxng) - Free metasearch engine aggregating results without tracking or profiling.
- [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) - A lightning-fast search engine API bringing AI-powered hybrid search to your sites and applications.
- [marqo-ai/marqo](https://github.com/marqo-ai/marqo) - Ecommerce Search and Discovery - marqo.ai.
- [vespa-engine/vespa](https://github.com/vespa-engine/vespa) - Large-scale AI search platform for hybrid text and vector retrieval at internet scale.
- [typesense/typesense](https://github.com/typesense/typesense) - Fast typo-tolerant search engine with vector and hybrid search plus built-in RAG.
- [manticoresoftware/manticoresearch](https://github.com/manticoresoftware/manticoresearch) - Open-source search database for full-text, vector, and hybrid search.
- [oramasearch/orama](https://github.com/oramasearch/orama) - A complete search engine and RAG pipeline for browser and server.
- [DeepBlueDynamics/lume](https://github.com/DeepBlueDynamics/lume) - A small, crazy-fast hybrid search engine written in Rust.
- [cameodb/cameodb](https://github.com/cameodb/cameodb) - CameoDB: the unified hybrid-search database engine.
- [paradedb/paradedb](https://github.com/paradedb/paradedb) - Postgres extension adding BM25 full-text search and hybrid retrieval.
- [MinishLab/semble](https://github.com/MinishLab/semble) - Fast and Accurate Code Search for Agents. Uses 99% fewer tokens than grep+read.
- [ItzCrazyKns/Vane](https://github.com/ItzCrazyKns/Vane) - Vane is an AI-powered answering engine.
- [valeriansaliou/sonic](https://github.com/valeriansaliou/sonic) - Lightweight schema-less search backend, an Elasticsearch alternative that runs on a few MB of RAM.
- [vcaesar/riot](https://github.com/vcaesar/riot) - Distributed text and vector search engine written in Go.
- [mixedbread-ai/mgrep](https://github.com/mixedbread-ai/mgrep) - CLI tool for semantic search across code, images, PDFs, and files.
- [apache/lucene](https://github.com/apache/lucene) - Apache's open-source Java full-text search library.
- [swirlai/swirl-search](https://github.com/swirlai/swirl-search) - Federated AI search and RAG that queries 100+ apps without moving your data.
- [SeekStorm/SeekStorm](https://github.com/SeekStorm/SeekStorm) - In-process vector and lexical search library and multi-tenant server in Rust.
- [NotJoeMartinez/yt-fts](https://github.com/NotJoeMartinez/yt-fts) - YouTube Full Text Search for searching all of YouTube from the command line.
- [BeaconBay/ck](https://github.com/BeaconBay/ck) - A hybrid BM25 and semantic grep-like search tool designed for both AI and human use.
- [o19s/elasticsearch-learning-to-rank](https://github.com/o19s/elasticsearch-learning-to-rank) - Elasticsearch plugin for machine learning-based search relevance ranking.
- [fergiemcdowall/search-index](https://github.com/fergiemcdowall/search-index) - A persistent, offline-first full-text search library for browsers and Node.js.
- [kantord/SeaGOAT](https://github.com/kantord/SeaGOAT) - Local-first semantic code search engine using embeddings and vector search.
- [pisa-engine/pisa](https://github.com/pisa-engine/pisa) - High-performance inverted index and search engine library for academic information retrieval.
- [deedy5/ddgs](https://github.com/deedy5/ddgs) - Python metasearch library that aggregates results from many web search services.

**Embeddings, rerankers & search**

- [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers) - Standard library for embedding models and cross-encoder rerankers.
- [FlagOpen/FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding) - BGE embeddings and rerankers; strong open baselines.
- [xhluca/bm25s](https://github.com/xhluca/bm25s) - Fast BM25 in Python for the lexical half of hybrid search.
- [NovaSearch-Team/RAG-Retrieval](https://github.com/NovaSearch-Team/RAG-Retrieval) - Unify efficient fine-tuning of RAG retrieval: embeddings and rerankers.
- [castorini/rank_llm](https://github.com/castorini/rank_llm) - RankLLM: Python toolkit for reproducible information retrieval research.
- [ielab/llm-rankers](https://github.com/ielab/llm-rankers) - Document ranking with large language models: pointwise, listwise, and setwise.
- [huggingface/text-embeddings-inference](https://github.com/huggingface/text-embeddings-inference) - A blazing fast inference solution for text embeddings models.
- [castorini/pyserini](https://github.com/castorini/pyserini) - Pyserini: Python toolkit for reproducible IR research with sparse and dense retrieval.
- [michaelfeil/infinity](https://github.com/michaelfeil/infinity) - Infinity: high-throughput, low-latency serving for embeddings and rerankers.
- [superlinked/sie](https://github.com/superlinked/sie) - Open-source inference server and production cluster for agent models.
- [AnswerDotAI/rerankers](https://github.com/AnswerDotAI/rerankers) - Unified API for reranker models in retrieval pipelines.
- [dorianbrown/rank_bm25](https://github.com/dorianbrown/rank_bm25) - BM25 ranking for lexical search in Python.
- [qdrant/fastembed](https://github.com/qdrant/fastembed) - Fast, lightweight Python library for state-of-the-art text embeddings.
- [MinishLab/model2vec](https://github.com/MinishLab/model2vec) - Python library for fast static text embeddings.
- [run-llama/semtools](https://github.com/run-llama/semtools) - Command-line tools for semantic search and document parsing.
- [netease-youdao/BCEmbedding](https://github.com/netease-youdao/BCEmbedding) - Open-source embedding and reranker models from Netease Youdao for RAG products.
- [Tencent/WeMM-Embedding](https://github.com/Tencent/WeMM-Embedding) - Universal multimodal embedding models from Tencent's WeChat team for retrieval.
- [AnswerDotAI/ModernBERT](https://github.com/AnswerDotAI/ModernBERT) - An optimized, modernized version of the BERT model for embeddings and search tasks.
- [McGill-NLP/llm2vec](https://github.com/McGill-NLP/llm2vec) - Code for 'LLM2Vec: Large Language Models Are Secretly Powerful Text Encoders'.
- [Dicklesworthstone/swiss_army_llama](https://github.com/Dicklesworthstone/swiss_army_llama) - FastAPI service for semantic text search using precomputed embeddings.
- [anush008/fastembed-rs](https://github.com/anush008/fastembed-rs) - Rust library for local vector embeddings and reranking.
- [PrithivirajDamodaran/FlashRank](https://github.com/PrithivirajDamodaran/FlashRank) - Lightweight, fast re-ranking library for search and retrieval pipelines using LLMs and cross-encoders.

**RAG frameworks & techniques**

- [neuml/txtai](https://github.com/neuml/txtai) - All-in-one AI framework for semantic search and LLM orchestration.
- [OSU-NLP-Group/HippoRAG](https://github.com/OSU-NLP-Group/HippoRAG) - [NeurIPS'24] RAG framework inspired by human long-term memory for deeper multi-hop reasoning.
- [HKUDS/RAG-Anything](https://github.com/HKUDS/RAG-Anything) - All-in-one multimodal RAG framework.
- [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) - Advanced RAG techniques, each with runnable code.
- [pguso/rag-from-scratch](https://github.com/pguso/rag-from-scratch) - Build RAG from scratch with local models, no black boxes.
- [jamwithai/production-agentic-rag-course](https://github.com/jamwithai/production-agentic-rag-course) - Production agentic RAG course.
- [upstash/context7](https://github.com/upstash/context7) - Up-to-date library documentation served to LLMs and editors.
- [pathwaycom/pathway](https://github.com/pathwaycom/pathway) - Python ETL framework for stream processing, real-time analytics, LLM pipelines, and RAG.
- [pathwaycom/serviette](https://github.com/pathwaycom/serviette) - Ready-to-run cloud templates for RAG, AI pipelines, and enterprise search with live data.
- [The-Vibe-Company/quivr](https://github.com/The-Vibe-Company/quivr) - Opiniated RAG for integrating GenAI in your apps 🧠   Focus on your product rather than the RAG.
- [onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx) - Open Source AI Platform - AI Chat with advanced features that works with every LLM.
- [infiniflow/ragflow](https://github.com/infiniflow/ragflow) - RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG) engine that fuses.
- [zylon-ai/private-gpt](https://github.com/zylon-ai/private-gpt) - Complete API layer for private AI applications on local models: RAG, skills, tools, MCP.
- [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) - PageIndex: Document Index for Vectorless, Reasoning-based RAG.
- [llmware-ai/llmware](https://github.com/llmware-ai/llmware) - Unified framework for enterprise RAG pipelines with small specialized models.
- [OpenBMB/UltraRAG](https://github.com/OpenBMB/UltraRAG) - Low-code MCP framework for building complex, innovative RAG pipelines.
- [Azure/agent-landing-zone](https://github.com/Azure/agent-landing-zone) - Enterprise-grade accelerator for agentic RAG on Azure.
- [memfreeme/memfree](https://github.com/memfreeme/memfree) - MemFree: hybrid AI search engine and AI page generator.
- [ggozad/haiku.rag](https://github.com/ggozad/haiku.rag) - Agentic RAG for local and self-hosted document search with hybrid retrieval.
- [notadev-iamaura/OneRAG](https://github.com/notadev-iamaura/OneRAG) - Production-ready RAG framework with 1-line config swaps for providers.
- [MoMoM101/RAG-ReActAgent](https://github.com/MoMoM101/RAG-ReActAgent) - Retrieval-augmented generation system with a ReAct agent loop.
- [flamehaven01/Flamehaven-Filesearch](https://github.com/flamehaven01/Flamehaven-Filesearch) - Self-hosted RAG search engine: 34 formats, BM25 plus hybrid search.
- [hanxiao/searchbox](https://github.com/hanxiao/searchbox) - Airgapped closed-corpus QA: a self-hosted agent explores documents and answers.
- [Tencent/WeKnora](https://github.com/Tencent/WeKnora) - LLM knowledge platform that turns documents into queryable RAG and agent workflows.
- [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense) - Privacy-focused open source NotebookLM alternative with RAG over your own sources.
- [zilliztech/deep-searcher](https://github.com/zilliztech/deep-searcher) - Deep research over private data using reasoning models and vector search.
- [labring/FastGPT](https://github.com/labring/FastGPT) - FastGPT is a knowledge-based platform built on the LLMs, offers a comprehensive suite of.
- [Minima-AI-Inc/minima](https://github.com/Minima-AI-Inc/minima) - On-premises conversational RAG with configurable containers.
- [netease-youdao/QAnything](https://github.com/netease-youdao/QAnything) - Question answering over documents with a web UI.
- [morphik-org/morphik-core](https://github.com/morphik-org/morphik-core) - Open-source multimodal retrieval engine for documents, images and video.
- [PromtEngineer/localGPT](https://github.com/PromtEngineer/localGPT) - Chat with your documents privately on your own device using GPT models.
- [StarTrail-org/PixelRAG](https://github.com/StarTrail-org/PixelRAG) - Pixel-native, scalable search for RAG and agents that skips web parsing.
- [VectifyAI/OpenKB](https://github.com/VectifyAI/OpenKB) - Open-source knowledge base for LLMs and agents, built around retrieval over your documents.
- [langflow-ai/openrag](https://github.com/langflow-ai/openrag) - Single-package RAG platform built on Langflow, Docling and OpenSearch.
- [GanymedeNil/document.ai](https://github.com/GanymedeNil/document.ai) - Traceable, version- and time-aware enterprise RAG system.
- [Zleap-AI/SAG](https://github.com/Zleap-AI/SAG) - Retrieval architecture and open-source knowledge base for RAG, for humans and agents.
- [devflowinc/trieve](https://github.com/devflowinc/trieve) - Platform for search, recommendations, and RAG via API.
- [agentset-ai/agentset](https://github.com/agentset-ai/agentset) - RAG platform with built-in citations, deep research, 22+ file formats and an MCP server.
- [SaiAkhil066/CORTEX-AI-SUPER-RAG](https://github.com/SaiAkhil066/CORTEX-AI-SUPER-RAG) - Enterprise retrieval and knowledge assistant with permission-aware RAG.
- [deepsense-ai/ragbits](https://github.com/deepsense-ai/ragbits) - Building blocks for GenAI apps covering RAG, document search, agents, guardrails and evaluation.
- [NirDiamant/Controllable-RAG-Agent](https://github.com/NirDiamant/Controllable-RAG-Agent) - Graph-based RAG agent for answering complex questions, built with LangGraph.
- [finic-ai/rag-stack](https://github.com/finic-ai/rag-stack) - Deploy a private ChatGPT alternative hosted within your VPC.
- [KruxAI/ragbuilder](https://github.com/KruxAI/ragbuilder) - Toolkit that builds and tunes a RAG setup for your data.
- [microsoft/KBLaM](https://github.com/microsoft/KBLaM) - Research code for KBLaM, a language model augmented with an external knowledge base.
- [via007/bilibili-rag](https://github.com/via007/bilibili-rag) - RAG pipeline for Bilibili favorites: voice transcription, vector retrieval, Q&A.
- [gomate-community/TrustRAG](https://github.com/gomate-community/TrustRAG) - RAG framework with reliable input and trusted output.
- [superlinear-ai/raglite](https://github.com/superlinear-ai/raglite) - A Python toolkit for Retrieval-Augmented Generation with DuckDB or PostgreSQL.
- [yokingma/SearChat](https://github.com/yokingma/SearChat) - AI chat interface with integrated search and deep research capabilities.

**Graph RAG**

- [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) - Simple, fast graph-based RAG.
- [microsoft/graphrag](https://github.com/microsoft/graphrag) - Microsoft's graph-based RAG for global questions over corpora.
- [OpenSPG/KAG](https://github.com/OpenSPG/KAG) - Logical-form-guided reasoning and retrieval framework over knowledge graphs.
- [benmaster82/Kwipu](https://github.com/benmaster82/Kwipu) - Ask questions across your Markdown notes using fully local Graph RAG.
- [pingcap/autoflow](https://github.com/pingcap/autoflow) - Graph RAG-based conversational knowledge base.
- [NVIDIA/context-aware-rag](https://github.com/NVIDIA/context-aware-rag) - Context-aware RAG library for knowledge graph ingestion and retrieval.
- [vitali87/code-graph-rag](https://github.com/vitali87/code-graph-rag) - The ultimate RAG for your monorepo: query and edit multi-language codebases.
- [hhy-huang/HiRAG](https://github.com/hhy-huang/HiRAG) - [EMNLP'25] HiRAG: easy-to-use Graph RAG with hierarchical retrieval.
- [raphaelmansuy/edgequake](https://github.com/raphaelmansuy/edgequake) - High-performance GraphRAG inspired by LightRAG.
- [automataIA/graphrag-rs](https://github.com/automataIA/graphrag-rs) - GraphRAG-rs: high-performance Rust implementation of GraphRAG.
- [LHRLAB/HyperGraphRAG](https://github.com/LHRLAB/HyperGraphRAG) - [NeurIPS 2025] HyperGraphRAG: retrieval-augmented generation over hypergraphs.
- [bibinprathap/VeritasGraph](https://github.com/bibinprathap/VeritasGraph) - VeritasGraph: open-source knowledge graph and GraphRAG framework.
- [PorunC/CodeWiki](https://github.com/PorunC/CodeWiki) - CodeWiki: knowledge platform analyzing repositories into AST graphs.
- [Muvon/octocode](https://github.com/Muvon/octocode) - Structural code intelligence for AI agents: semantic search and knowledge graphs.
- [gibram-io/gibram](https://github.com/gibram-io/gibram) - GibRAM: in-memory knowledge graph server designed for retrieval.
- [lyon-industries/graphrag-workbench](https://github.com/lyon-industries/graphrag-workbench) - Interactive 3D visualization of knowledge graphs generated by GraphRAG.
- [Abhishek-Aditya-bs/CodeGraph](https://github.com/Abhishek-Aditya-bs/CodeGraph) - GraphRAG over any codebase: a Neo4j knowledge graph of code entities.
- [FareedKhan-dev/agentic-knowledge-graph](https://github.com/FareedKhan-dev/agentic-knowledge-graph) - Knowledge-graph RAG built from structured metadata instead of LLM extraction.
- [yonk-labs/pg-raggraph](https://github.com/yonk-labs/pg-raggraph) - PostgreSQL-native GraphRAG: vector search, full-text, and knowledge graphs.
- [awslabs/unified-kg-rag-on-aws](https://github.com/awslabs/unified-kg-rag-on-aws) - AWS-native knowledge graph RAG framework unifying graph-retrieval approaches.
- [AmirhosseinHonardoust/Graph-RAG-Engine](https://github.com/AmirhosseinHonardoust/Graph-RAG-Engine) - An explainable AI system combining graph intelligence and vector search.
- [Aliu-AiRobot/ESEILANE](https://github.com/Aliu-AiRobot/ESEILANE) - High-performance knowledge graph engine for AI, LLMs, and GraphRAG.
- [intuit/infigraph](https://github.com/intuit/infigraph) - AST-powered code intelligence engine: graph database plus hybrid semantic search.
- [neo4j-labs/llm-graph-builder](https://github.com/neo4j-labs/llm-graph-builder) - Builds Neo4j knowledge graphs from unstructured documents using LLMs.
- [abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus) - GitNexus: The Zero-Server Code Intelligence Engine.
- [rahulnyk/knowledge_graph](https://github.com/rahulnyk/knowledge_graph) - A tool to convert text into knowledge graphs for graph-augmented generation.
- [gusye1234/nano-graphrag](https://github.com/gusye1234/nano-graphrag) - A simple, easy-to-hack GraphRAG implementation.
- [neo4j/neo4j-graphrag-python](https://github.com/neo4j/neo4j-graphrag-python) - Python library for building GraphRAG applications with Neo4j.
- [apecloud/ApeRAG](https://github.com/apecloud/ApeRAG) - Production-ready GraphRAG with multi-modal indexing, AI agents, MCP support, and scalable K8s deployment.
- [TencentCloudADP/youtu-graphrag](https://github.com/TencentCloudADP/youtu-graphrag) - GraphRAG system with vertically unified agents for complex reasoning.
- [TheAiSingularity/graphrag-local-ollama](https://github.com/TheAiSingularity/graphrag-local-ollama) - Local models support for Microsoft's GraphRAG using Ollama.
- [FalkorDB/GraphRAG-SDK](https://github.com/FalkorDB/GraphRAG-SDK) - An SDK for implementing and scaling Graph-based Retrieval Augmented Generation applications.
- [HelixDB/helix-foundry](https://github.com/HelixDB/helix-foundry) - Builds a knowledge graph from company data so agents can answer with cited sources.

**Semantic caching**

- [zilliztech/GPTCache](https://github.com/zilliztech/GPTCache) - Semantic cache for LLMs, fully integrated with LangChain and LlamaIndex.
- [messkan/prompt-cache](https://github.com/messkan/prompt-cache) - Cut LLM costs by up to 80% with sub-millisecond cached responses.
- [vcache-project/vCache](https://github.com/vcache-project/vCache) - Reliable and efficient semantic prompt caching with vCache.
- [botirkhaltaev/semanticcache](https://github.com/botirkhaltaev/semanticcache) - A Go library for semantic caching with LRU eviction.
- [nickleodoen/ferrocache](https://github.com/nickleodoen/ferrocache) - A distributed semantic cache service for LLM applications.
- [Cozymori/VectorWave](https://github.com/Cozymori/VectorWave) - One decorator for semantic caching plus golden-data regression testing.
- [mpaymenremora/CacheCraft](https://github.com/mpaymenremora/CacheCraft) - Semantic cache strategy bench: replay recorded request traces.

**RAG evaluation & benchmarks**

- [zilliztech/VectorDBBench](https://github.com/zilliztech/VectorDBBench) - Benchmark suite for vector databases.
- [xmpuspus/kb-arena](https://github.com/xmpuspus/kb-arena) - Benchmark 19 retrieval architectures: vector, contextual, and knowledge-based.
- [RUC-NLPIR/FlashRAG](https://github.com/RUC-NLPIR/FlashRAG) - Python toolkit for reproducing and benchmarking efficient RAG pipelines.
- [xerj-org/xerj](https://github.com/xerj-org/xerj) - Local-first search engine and MCP server for AI agents; one Rust binary indexes code and docs.
- [asciimoo/nogon](https://github.com/asciimoo/nogon) - Personal web-history search engine.
- [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) - An Open Source implementation of Notebook LM with more flexibility and features.
- [HKUDS/VideoRAG](https://github.com/HKUDS/VideoRAG) - VideoRAG: chat with your videos, a retrieval-augmented generation framework for video understanding.
- [cocoindex-io/cocoindex](https://github.com/cocoindex-io/cocoindex) - Incremental engine for long-horizon agents.
- [GiovanniPasq/agentic-rag-for-dummies](https://github.com/GiovanniPasq/agentic-rag-for-dummies) - A modular Agentic RAG built with LangGraph: learn Retrieval-Augmented Generation agents in minutes.
- [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) - Python framework for building semantic, graph-based reasoning layers over data for LLM and agent workflows.
- [Marker-Inc-Korea/AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) - Your personal librarian agent: ask anything on your computer, organize files and remember what matters.
- [tobi/qmd](https://github.com/tobi/qmd) - On-device search engine for notes, docs and knowledge bases: BM25, vector search and LLM re-ranking, built for agentic flows.
- [KrisWuli006/k-graph-saas](https://github.com/KrisWuli006/k-graph-saas) - Self-hosted multi-tenant GraphRAG knowledge-graph platform with entity extraction, cited Q&A and Docker private deployment.
