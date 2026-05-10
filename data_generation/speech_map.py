# speech_map.py

def get_python_to_speech_map():
    """
    Returns a dictionary of Regex patterns to "Spoken English".
    Ordered by complexity to prevent partial replacements 
    (e.g., replacing '=' before '==' is handled by order).
    """
    return {
        # --- Comparison & Logic ---
        r"==": " equals equals ",
        r"!=": " not equal to ",
        r">=": " greater than or equal to ",
        r"<=": " less than or equal to ",
        r" and ": " and ",
        r" or ": " or ",
        r" not ": " not ",
        
        # --- Assignments & Math ---
        r"\+=": " plus equals ",
        r"-=": " minus equals ",
        r"\*=": " times equals ",
        r"/=": " divided by equals ",
        r"=": " equals ",
        r"\+": " plus ",
        r"-": " minus ",
        r"\*": " times ",
        r"/": " divided by ",
        r"%": " mod ",
        
        # --- Brackets & Structure ---
        r"\(": " open paren ",
        r"\)": " close paren ",
        r"\[": " open bracket ",
        r"\]": " close bracket ",
        r"\{": " open brace ",
        r"\}": " close brace ",
        
        # --- Python Specifics ---
        r"def ": " define function ",
        r"class ": " define class ",
        r"return ": " return ",
        r"import ": " import ",
        r"from ": " from ",
        r"if ": " if ",
        r"else:": " else ",
        r"elif ": " else if ",
        r"for ": " for ",
        r"while ": " while ",
        r"in ": " in ",
        r"try:": " try ",
        r"except:": " except ",
        
        # --- Symbols ---
        r":": " colon ",
        r",": " comma ",
        r"\.": " dot ",
        r"\"": " quote ",
        r"'": " single quote ",
        r"__": " dunder ",   # Handles __init__ -> "dunder init"
        r"_": " underscore ",
        r"#": " comment "
    }