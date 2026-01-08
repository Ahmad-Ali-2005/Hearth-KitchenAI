# Flan-T5 Model Files

## Place your fine-tuned Flan-T5 checkpoint files here

Copy the contents of your Google Drive folder:
`/content/drive/My Drive/results/checkpoint-5703`

Required files:
- config.json
- pytorch_model.bin (or model.safetensors)
- tokenizer_config.json
- special_tokens_map.json
- spiece.model (SentencePiece tokenizer)
- generation_config.json (if available)

Once files are copied, restart the Django server to load the models.
