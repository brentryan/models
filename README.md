# models

Model files for the in-browser chat on [brentryan.com](https://brentryan.com), served by GitHub Pages at `https://brentryan.com/models/`.

Files are copied from Hugging Face by the "Fetch model" workflow (Actions tab, Run workflow). Each model lands in `<name>/resolve/main/`, the layout WebLLM expects, so `https://brentryan.com/models/<name>/` works as a model URL.

GGUF models for the CPU engine come as one large file. The "Fetch GGUF model" workflow splits it into parts under 100 MB in `<name>/`, and the model URL is the first part.

Limits: GitHub Pages serves files up to 100 MB and sites up to about 1 GB. The workflow fails if a file is too large. Each model keeps its own licence; check it allows redistribution before fetching.
