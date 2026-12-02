import sys

# Token Constants
IDENTIFIER = 1;
BOOLEAN = 2;
INTEGER = 3;
STRING = 4;
ASSIGNMENT = 5;
LEFT_OBJECT_BRACKET = 6;
RIGHT_OBJECT_BRACKET = 7;
LEFT_ARRAY_BRACKET = 8;
RIGHT_ARRAY_BRACKET = 9;
DECL_TERMINATOR = 10;
ARRAY_TERMINATOR = 11;


def is_part_of_identifier(char: str, is_first: bool) -> bool:
    if is_first:
        return (char[0] >= 'a' and char[0] <= 'z') or (char[0] >= 'A' and char[0] <= 'Z');
    else:
        return (char[0] >= 'a' and char[0] <= 'z') or (char[0] >= 'A' and char[0] <= 'Z') or (char[0] >= '0' and char[0] <= '9') or char[0] == '-' or char[0] == '_';

def is_part_of_integer(char: str, is_first:bool) -> bool:
    if is_first:
        return (char[0] >= '1' and char[0] <= '9');
    else:
        return (char[0] >= '0' and char[0] <= '9');




def lex_all(lang: str) -> list:

    tokens = [];
    errored = False;
    
    current_index = 0;
    lang_len = len(lang);

    while current_index < lang_len:
        (cur_ind, token) = get_next_token(current_index, lang);
        if cur_ind == -1:
            errored = True;
            break;
        elif cur_ind != -2:
            tokens.append(token);
            current_index = cur_ind;
            

    if not errored:
        return tokens;
    else:
        print("error with lexing");
        


def get_next_token(current_index: int, lang: str) -> (int, (int, str | int | bool)):
    lang_len = len(lang);
    if current_index >= lang_len:
        return (-2, (current_index, 0));
    while lang[current_index] == ' ' or lang[current_index] == '\n' or lang[current_index] == '\t':
        current_index += 1;
        if current_index >= lang_len:
            return (-2, (current_index, 0));
    if is_part_of_identifier(lang[current_index], True):
        identifier = lang[current_index];
        current_index += 1;
        while current_index < lang_len and is_part_of_identifier(lang[current_index], False):
            identifier += lang[current_index];
            current_index += 1;
        if identifier == "true":
            return (current_index, (BOOLEAN, True));
        elif identifier == "false":
            return (current_index, (BOOLEAN, False));
        else:
            return (current_index, (IDENTIFIER, identifier));
    elif is_part_of_integer(lang[current_index], True):
        integer = lang[current_index];
        current_index += 1;
        while current_index < lang_len and is_part_of_integer(lang[current_index], False):
            integer += lang[current_index];
            current_index += 1;
        integer = int(integer);
        return (current_index, (INTEGER, integer));
    elif lang[current_index] == '"':
        current_index += 1;
        string_type = '';
        last_was_backslash = False;
        while current_index < lang_len and (last_was_backslash or lang[current_index] != '"'):
            if last_was_backslash:
                if lang[current_index] == '\\':
                    string_type += '\\';
                    last_was_backslash = False;
                elif lang[current_index] == '"':
                    string_type += '"';
                    last_was_backslash = False;
            else:
                if lang[current_index] == '\\':
                    last_was_backslash = True;
                else:
                    string_type += lang[current_index];
            current_index += 1;
        if current_index >= lang_len or lang[current_index] != '"':
            return (-1, (current_index, 0));
        current_index += 1;
        return (current_index, (STRING, string_type));
    elif lang[current_index] == '{':
        current_index += 1;
        return (current_index, (LEFT_OBJECT_BRACKET, 0));
    elif lang[current_index] == '}':
        current_index += 1;
        return (current_index, (RIGHT_OBJECT_BRACKET, 0));
    elif lang[current_index] == '[':
        current_index += 1;
        return (current_index, (LEFT_ARRAY_BRACKET, 0));
    elif lang[current_index] == ']':
        current_index += 1;
        return (current_index, (LEFT_ARRAY_BRACKET, 0));
    elif lang[current_index] == ';':
        current_index += 1;
        return (current_index, (DECL_TERMINATOR, 0));
    elif lang[current_index] == ',':
        current_index += 1;
        return (current_index, (ARRAY_TERMINATOR, 0));
    elif lang[current_index] == '<':
        current_index += 1;
        if current_index < lang_len and lang[current_index] == '-':
            current_index += 1;
            return (current_index, (ASSIGNMENT, 0));
        else:
            return (-1, (current_index, 0));
    else:
        return (-1, (current_index, 0));
        
    
    
if __name__ == "__main__":
    print(lex_all(sys.stdin.read()))
