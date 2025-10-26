# GEC-model

to setup environment, use conda to initialize t5_env from environment.yml

get_sentence.py outputs original_sentences.txt from m2 files

errant was used instead of m2scorer bcs it needs python2 which i am too lazy to setup.

"errant_parallel -orig original_sentences.txt -cor output.txt -out model_output.m2" creates a m2 file from the changes the model made.

note: errant
"errant_compare -hyp model_output.m2 -ref [golden standard]" compares model_output with the golden standard.

base model without fine tuning
<img width="1091" height="96" alt="image" src="https://github.com/user-attachments/assets/64db0e46-1834-4eaf-ab70-e113cd331076" />
