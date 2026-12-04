from .day_solver import DaySolver


class Day4Solver(DaySolver[list[str]]):
    def parse(self, input: str) -> list[str]:
        return input.splitlines()

    def _length_n_instruction(self, code: str, n: int) -> str | None:
        if n <= 0 or n > len(code):
            return None
        result = ""
        for start in range(n):
            candidates = {c for c in code[start::n] if c != "?"}
            match len(candidates):
                case 0:
                    result = result + "?"
                case 1:
                    (fixed_value,) = candidates
                    result = result + fixed_value
                case _:
                    return None
        return result

    def _min_length_instruction(self, code: str) -> str:
        if len(code) <= 1:
            return code
        for n in range(1, len(code)):
            maybe_instruction = self._length_n_instruction(code, n)
            if maybe_instruction:
                return maybe_instruction
        return code

    def solve_part1(self, input: list[str]) -> str:
        instructions = (self._min_length_instruction(code) for code in input)
        result = sum(len(instr) for instr in instructions)
        return str(result)

    def solve_part2(self, input: list[str]) -> str:
        code = "".join(input)
        instruction = self._min_length_instruction(code)
        result = len(instruction)
        return str(result)
