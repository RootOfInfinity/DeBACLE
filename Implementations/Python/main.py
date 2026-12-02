import sys;
import lex_all from lex;

if __name__ == "__main__":
    all_text = sys.stdin.read();
    print(lex_all(all_text));
