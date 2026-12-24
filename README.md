# Turkish document retrieval · graduation project companion

What happens when the query has no overlap with the document? Compare the responses below or run the example locally.

![Turkish document retrieval · graduation project companion](https://raw.githubusercontent.com/Ali8183/Ali8183/main/assets/retrieval.gif)

*Recorded command output from the standalone keyword demo.*

My desktop document assistant indexes PDF, DOCX and TXT collections locally. The full application splits text at section boundaries, combines FAISS similarity search with BM25, then passes retrieved passages to Qwen via Ollama. It tracks source names and page references so readers can check the answer.

## Try the retrieval step

This standalone teaching example illustrates Turkish casing, evidence ranking and source references with three synthetic passages. It uses only Python 3.10+ and ranks by query term coverage. It excludes the private document collection, embedding index and generation layer.

```sh
python retrieve.py "KAYNAK BİLGİSİ"
python retrieve.py "deprem"
python -m unittest -v
```

The first query returns page 4 of Kılavuz. The second returns no match. Try a synonym with no shared words to see where this baseline falls short and why the desktop app uses semantic retrieval.
