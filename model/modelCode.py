from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, AutoModelForSequenceClassification, pipeline

model_path_t5 = "/content/drive/My Drive/results/checkpoint-5703"
tokenizer_t5 = AutoTokenizer.from_pretrained(model_path_t5)
model_t5 = AutoModelForSeq2SeqLM.from_pretrained(model_path_t5)

model_path_distilbert = "/content/drive/MyDrive/best_distilbert_model"
tokenizer_distilbert = AutoTokenizer.from_pretrained(model_path_distilbert)
model_distilbert = AutoModelForSequenceClassification.from_pretrained(model_path_distilbert)

text_classifier = pipeline("text-classification", model=model_distilbert, tokenizer=tokenizer_distilbert)

prompt = "GIVE PROMPT HERE"
labels = {
    "LABEL_1" : "[INGREDIENTS]",
    "LABEL_2" : "[FLAVOR]",
    "LABEL_3" : "[RECIPE TITLE]",
    "LABEL_4" : "[APPROVAL]",
    "LABEL_5" : "[REJECTION]",
    "LABEL_6" : "[GENERAL QUESTION]",
    "LABEL_0" : "[UNRELATED INPUT]",
}
# Tokenize input
def output_function(prompt,labels):

  tag = text_classifier(prompt)
  value = tag[0]['label']
  tag = labels[value]
  prompt = tag + prompt
  inputs = tokenizer_t5(prompt, return_tensors="pt")

  output_ids = model_t5.generate(
      **inputs,
      max_length=500,
      num_beams=5,
      temperature=0.8,
      top_k=50,
      top_p=0.9,
      repetition_penalty=1.3,
      no_repeat_ngram_size=3,
      early_stopping=True
  )
  output_text = tokenizer_t5.decode(output_ids[0], skip_special_tokens=True)
  return output_text