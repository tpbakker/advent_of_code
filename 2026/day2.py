# examples and input

EXAMPLE_1 = "obbvb"
EXAMPLE_2 = "roygbv"
EXAMPLE_3 = "vbgyor"
EXAMPLE_4 = "vvvvvv"
EXAMPLE_5 = "rybryb"
EXAMPLE_6 = "vrvbvg"
EXAMPLE_7 = "groovyyoyo"
EXAMPLE_8 = "roygbvroygbvroygbv"
PUZZLE_INPUT = "vgrgbgrrbgrobgbrvrgrbrooggrggggoggrorrgvvgrrovgvgbgbrgvbrgoroggrrrrorrrogbrogogrggbrrrovggbrrvrogvrgbboogrbbvvoorvggrbbooorbbovroobrorrgogbgggggorbogbbrbrooogbrvgvoogovvobborgvgvgovrgbvobgogrvroorbgrbgrroogorvggrogvrrvoogooggobobrrgborgvrogbgbvvrvgvoobrborrbgrbrbgvvgogoovbooororovgrrgrgbbgggroovoorrrrorvbrbrrobrggrrrbgogogggvvgrvbbrooggbbbobrroggggorovbbrgrovggogogogrbgvgbgobvrbbobgogvorvbbogorobvvovrorvororgbogorggvgborrrrrvoggoogogrvogorrggrrgbvbobgovrrbrrrbrgorbrvogovvgrgvbrbvbbbbrvoobogrbrogbgroborbrrobrgoorbrovorvobgbggbbgoborggorgorovrbobgbggogoogrborrorvrggbggobbbrbgrrggbggrrggvrbvrroovvgrrbbrrororgbbgobvogoorogvgogvgrorrogrgbrgroggovborgbrobbgogvvvbrgrrgbbrvrorrvvbrvorgbbbooroobbbooorvrgvgbggogggorgrrgrbgbbooobgbrrgrbrbbobvbobrgvroooovorvgggbgobbbbbbgorrrvvrrggvbggobroggoggrrogvoogorrgrgrbggbbggbrrobbrrbrggogorvgggvrgoggbrooggovorggoorvrgooovbggorvggrbrorbbrvoovogobgobgvbgbggrrgorrrorvogbrobogggrrgorgbrooorgrvrgrggobggrgrrbggobrrvrgbrbobbvorrbboobbrgvoogrrrrgoorgbobvbvgbrvggvoorvggvorgggvrrbgbroborgrgggoooobborggorvbgvrrvbgobogbogogrrgoggvbogrbvgvg"

# functions

def find_step(current_pos, next_pos, sequence):
    if sequence.index(current_pos) < sequence.index(next_pos):
        return sequence.index(next_pos) - sequence.index(current_pos)
    else:
        return sequence.index(next_pos) - sequence.index(current_pos) + len(sequence)

def find_distance(program, sequence):
    current_letter = sequence[0]
    total_distance = 0
    for step in program:
        total_distance += find_step(current_letter, step, sequence)
        current_letter = step
    return total_distance

def rearrange_program(program, sequence):
    current_letter = sequence[0]
    highest_distance = len(sequence)
    new_program = ""
    for n in range(len(program)):
        for step in program:
            if find_step(current_letter, step, sequence) == highest_distance:
                new_program += step
                program = program[:program.index(step)] + program[program.index(step) + 1:]
                continue
        highest_distance -= 1
    return new_program


def rearrange_program_v2(program, sequence):
    new_program = ""
    for letter in sequence[0] + sequence[:0:-1]:
        if letter in program:
            new_program += program.count(letter) * letter
            program.replace(letter, "", program.count(letter))
    print(new_program)
    return new_program

# change data

data = PUZZLE_INPUT
order = "roygbv"

# define and print answers

answer_a = find_distance(data, order)
answer_b = find_distance(rearrange_program_v2(data, order), order)

print(answer_a)
print(answer_b)
