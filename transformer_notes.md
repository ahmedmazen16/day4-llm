# Transformer & LLM Notes — Day 4

## 1. Tokens
A token is a small chunk of text, often part of a word (about ¾ of an English word on average). Models read and write text as tokens, not letters or whole words. You pay per token, for both the input (your prompt) and the output (the answer), and output tokens cost more. Each model also has a maximum number of tokens it can handle at once, called the context window.

## 2. Embeddings
An embedding turns a word (or token, sentence or document) into a vector: a long list of numbers that represents its meaning. Words with similar meanings get similar vectors, so they sit close together. For example, "supplier" and "vendor" are close, while "supplier" and "giraffe" are far apart. Because similarity can be measured with math, embeddings let AI search by meaning instead of exact words.

## 3. Attention
Many words have more than one meaning, and the model needs context to choose the right one. Attention lets each word look at every other word in the sentence and decide which ones matter most for its meaning.

Example: in "I ordered equipment from Amazon," attention links "ordered" to "equipment" and "Amazon" (so it means a purchase), and links "Amazon" to "ordered" (so it means the company, not the river). Unlike older models that read word by word, attention connects all the words at once, even ones far apart.

## 4. Generating text
An LLM only ever predicts the next token. It picks the most likely next token (e.g. "The capital of Egypt is" → "Cairo"), adds it to the end of the text, and feeds the whole text back in to predict the next one. It repeats this loop one token at a time until it predicts a special end token (`finish_reason = "stop"`) or reaches the `max_tokens` limit (`finish_reason = "length"`). Inside each step, the transformer's stacked attention layers build up an understanding of the text so far.

## 5. Chat model vs. embedding model
A chat model takes text and generates new text, for conversation, writing and answering questions. An embedding model takes text and returns a vector (a list of numbers) that represents its meaning; it never writes words. Embedding models are used for search by meaning, grouping similar texts, and finding relevant documents. In RAG they work together: the embedding model finds the right information, and the chat model writes the answer from it.
