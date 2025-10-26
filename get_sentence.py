# get and print original sentences from a input file

# use sys.argv to get the input file name
import sys

def main():
    with open(sys.argv[1], 'r') as f:
        for line in f:
            if line.startswith('S '):
                original_sentence = line[2:].strip()
                with open('original_sentences.txt', 'a') as out_f:
                    out_f.write(original_sentence + '\n')

if __name__ == "__main__":
    main()