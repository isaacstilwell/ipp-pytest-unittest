import sys
import io

HASH = 'uppercasesucks'

NUM_MAP = {
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9,
    'ten': 10,
}

WORD_MAP = {
    'let': ' ( ',
    'the result of': ' ( ',
    ',': ' , ',
    'times': ' * ',
    'divided by': ' / ',
    'plus': ' + ',
    'minus': ' - ',
    'equal': ' = ',
    'calculate': ' ',
    'new section': 'clear'
}

class NaturalLanguageCalculator():
    def __init__(self):
        self.arguments = []
        self.vars = {}
        self.results = []

    def solve_file(self, fd):
        self._parse_file(fd)
        self.results = [self._evaluate(a) for a in self.arguments]
        self.results = list(filter(lambda r: r is not None, self.results))
        self._write_solutions(fd)

    def solve_equation(self, eqn):
        if "zero" in eqn.lower():
            raise ValueError("Zeros are not yet supported by this calculator!")
        self.arguments = [self._parse_line(eqn)]
        self.results = [self._evaluate(a) for a in self.arguments]
        self.results = list(filter(lambda r: r is not None, self.results))
        return self.results[0]

    def _parse_file(self, fd):
        with open(fd) as f:
            self.arguments = [self._parse_line(l) for l in f]

    def _parse_line(self, line):
        line_split = line.split()
        variables_to_set = []
        hashed_line = ''
        for idx, arg in enumerate(line_split):
            if (len(arg) == 1):
                variables_to_set.append(arg)
                hashed_line += f"{HASH} "
            else:
                hashed_line += f"{arg} "

        l = hashed_line.lower().strip('\n')

        for k, v in WORD_MAP.items():
            l = l.replace(k, v)

        l = l.split()

        while ',' in l:
            idx = l.index(',')
            prev_parens = l[:idx].count('(')
            prev_c_parens = l[:idx].count(')')
            for i in range(prev_parens - prev_c_parens):
                l.insert(idx + 1 + i, ')')
            del l[idx]

        while l.count('(') > l.count(')'):
            l.append(')')

        vars_idx = 0
        for idx, arg in enumerate(l):
            if arg == HASH:
                l[idx] = variables_to_set[vars_idx]
                vars_idx += 1

        return l

    def _evaluate(self, line):
        # print(f'evaluating {line}')
        if len(line) > 1:
            self._handle_parens(line)
            self._handle_eq(line)
            self._handle_md(line)
            self._handle_as(line)
        elif 'clear' in line:
            self._clear()
            return
        if line:
            return self._get_digit(line[0])

    def _handle_parens(self, line):
        while '(' in line:
            start = line.index('(')
            end = line.index(')')
            while line[start + 1:end].count('(') > line[start + 1:end].count(')'):
                end = line.index(')', end + 1)
            result = self._evaluate(line[start + 1:end])
            line[start:end + 1] = [result] if result else []

    def _handle_eq(self, line):
        while '=' in line:
            eq_idx = line.index('=')

            key = line[eq_idx - 1]
            val = self._get_digit(line[eq_idx + 1])

            self._update_vars(key, val)
            del line[eq_idx - 1:eq_idx + 2]


    def _handle_md(self, line):
        while '*' in line or '/' in line:
            times_idx = line.index('*') if '*' in line else float('inf')
            div_idx = line.index('/') if '/' in line else float('inf')
            closest_idx = min(times_idx, div_idx)

            multiply = closest_idx == times_idx

            left = line[closest_idx - 1]
            right = line[closest_idx + 1]
            line[closest_idx - 1:closest_idx + 2] = [self._m_d(left, right, multiply)]

    def _handle_as(self, line):
        while '+' in line or '-' in line:
            add_idx = line.index('+') if '+' in line else float('inf')
            sub_idx = line.index('-') if '-' in line else float('inf')
            closest_idx = min(add_idx, sub_idx)

            add = closest_idx == add_idx

            left = line[closest_idx - 1]
            right = line[closest_idx + 1]
            line[closest_idx - 1:closest_idx + 2] = [self._a_s(left, right, add)]

    def _get_solutions(self):
        return self.results

    def _write_solutions(self, fd):
        s = fd.rsplit(".")
        s[0] += '_solutions'
        fd_sol = s[0] + "." + s[1]
        with open(fd_sol, "w", encoding="utf-8") as f:
            for r in self.results:
                f.write(f"{r:.2f}\n")if type(r) == float else f.write(f"{r}\n")

    def _update_vars(self, k, v):
        self.vars[k] = v

    def _clear(self):
        self.vars = {}

    def _m_d(self, left, right, multiply):
        dig_l, dig_r = self._get_digit(left), self._get_digit(right)
        # print(f"m_d has {dig_l=}, {dig_r=} for {left=}, {right=}")
        return dig_l * dig_r if multiply else dig_l / dig_r

    def _a_s(self, left, right, add):
        dig_l, dig_r = self._get_digit(left), self._get_digit(right)
        return dig_l + dig_r if add else dig_l - dig_r

    def _get_digit(self, arg):
        if type(arg) == str:
            if arg in NUM_MAP.keys():
                return NUM_MAP[arg]
            elif arg in self.vars.keys():
                return self.vars[arg]
            else:
                return f"Error: no identifier '{arg}"
        else:
            return arg

def main():
    if sys.argv[1]:
        fd = sys.argv[1]
        calc = NaturalLanguageCalculator()
        calc.solve_file(fd)

if __name__ == "__main__":
    sys.exit(main())