# models

Model files for the in-browser chat on [brentryan.com](https://brentryan.com), served by GitHub Pages at `https://brentryan.com/models/`.

Files are copied from Hugging Face by the "Fetch model" workflow (Actions tab, Run workflow). Each model lands in `<name>/resolve/main/`, the layout WebLLM expects, so `https://brentryan.com/models/<name>/` works as a model URL.

A GitHub Pages site holds about 1 GB and serves files up to 100 MB, so a larger model is spread over several repos. This repo is part 1: the config, the tokenizer, the weight index and the first weight files. [brentryan/models-2](https://github.com/brentryan/models-2) is part 2. The weight index lists the files in part 2 by their full address. To add or update a model, run the workflow with the same input in each repo.

Each model keeps its own licence. Llama models are Built with Llama and come with Meta's licence and use policy in the model folder.
