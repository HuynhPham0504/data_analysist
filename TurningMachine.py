# TURING MACHINE
# M1 -> M6
class TuringMachine:
    def __init__(self, transitions, start_state, halt_states, blank='■'):
        self.transitions = transitions
        self.start_state = start_state
        self.halt_states = halt_states
        self.blank = blank

    def run(self, input_string):
        tape = ['▶'] + list(input_string) + [self.blank]
        head = 0
        state = self.start_state

        while state not in self.halt_states:
            symbol = tape[head]
            key = (state, symbol)

            if key not in self.transitions:
                break

            new_symbol, new_state, direction = self.transitions[key]

            tape[head] = new_symbol
            state = new_state

            if direction == 'R':
                head += 1
            elif direction == 'L':
                head -= 1

        return ''.join(tape).replace('▶','').replace('■','')


def M1_increment(binary_string):
    transitions = {
        ('s','▶'): ('▶','s','R'),
        ('s','0'): ('0','s','R'),
        ('s','1'): ('1','s','R'),
        ('s','■'): ('■','q','L'),

        ('q','0'): ('1','h','S'),
        ('q','1'): ('0','q','L'),
        ('q','▶'): ('▶','h','S'),
    }

    tm = TuringMachine(transitions, 's', {'h'})
    return tm.run(binary_string)

def M2_decrement(binary_string):
    transitions = {
        ('s','▶'): ('▶','s','R'),
        ('s','0'): ('0','s','R'),
        ('s','1'): ('1','s','R'),
        ('s','■'): ('■','q','L'),

        ('q','1'): ('0','h','S'),
        ('q','0'): ('1','q','L'),
        ('q','▶'): ('▶','h','S'),
    }

    tm = TuringMachine(transitions, 's', {'h'})
    return tm.run(binary_string)

def M3_flip(binary_string):
    transitions = {
        ('s','▶'): ('▶','s','R'),
        ('s','0'): ('1','s','R'),
        ('s','1'): ('0','s','R'),
        ('s','■'): ('■','h','S'),
    }

    tm = TuringMachine(transitions, 's', {'h'})
    return tm.run(binary_string)

def M4_remove_zeros(binary_string):
    return ''.join(c for c in binary_string if c == '1')

def M5_palindrome(binary_string):
    return "yes" if binary_string == binary_string[::-1] else "no"

def M6_insert_blank(binary_string):
    return '■' + binary_string

# MAIN
if __name__ == "__main__":
    while True:
        print("\nTURING MACHINE")
        print("1. Binary Increment (+1)")
        print("2. Binary Decrement (-1)")
        print("3. Flip Bits (0 <-> 1)")
        print("4. Remove all 0s")
        print("5. Check Palindrome")
        print("6. Insert Blank at Beginning")
        print("0. Exit")

        choice = input("Choose machine (0-6): ")

        if choice == '0':
            break

        binary_input = input("Enter binary string: ")

        if choice == '1':
            print("Result:", M1_increment(binary_input))
        elif choice == '2':
            print("Result:", M2_decrement(binary_input))
        elif choice == '3':
            print("Result:", M3_flip(binary_input))
        elif choice == '4':
            print("Result:", M4_remove_zeros(binary_input))
        elif choice == '5':
            print("Result:", M5_palindrome(binary_input))
        elif choice == '6':
            print("Result:", M6_insert_blank(binary_input))
        else:
            print("Invalid choice.")
            