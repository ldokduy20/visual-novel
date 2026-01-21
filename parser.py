current_line_number = 0
current_line_contents = ""

def error_builder(message: str) -> Exception:
    """
    Generic error builder for all parse_* functions in this module
    """
    global current_line_contents, current_line_number

    def get_number_size(num: int) -> int:
        """This needs allocation but forgive me I'm bad at maths"""
        return len(str(num))

    big_ass_pointies = (' ' * get_number_size(current_line_number)) + "\t" + "^" * len(current_line_contents)
    return Exception(f"{message}\n{current_line_number}\t{current_line_contents}\n{big_ass_pointies}")

def load_script_file(filename: str):
    global current_line_number, current_line_contents

    if filename.strip() == "":
        return
    
    with open(filename) as file:
        lines = file.readlines()
        for i, line in enumerate(lines):
            current_line_number = i
            current_line_contents = line
            if line.strip():
                parse_line()

def parse_line():
    global current_line_number, current_line_contents

    # TODO: Don't parse by commas
    tokens = [t.strip() for t in current_line_contents.split(",")]
    func_name = tokens[0]
    match func_name:
        case 'saidby':
            parse_saidby(tokens[1:])
        case _:
            raise error_builder(f"unknown function name '{func_name}'")
    

def parse_saidby(tokens: list[str]):
    if len(tokens) < 2:
        raise error_builder(f"not enough arguments provided for saidby: expected at least 2, got {len(tokens)}")
    
    # TODO: Add support for more directives
    actor_name, actor_msg = tokens
    actor_msg = actor_msg.removeprefix('"').removesuffix('"')

    print(f"!!! Actor named {actor_name} said \"{actor_msg}\"")