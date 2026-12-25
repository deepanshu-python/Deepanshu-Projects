"""A five-question Python quiz. Run with Python 3.8 or newer."""

QUESTIONS = [
    ('2 + 3 * 4', ('20', '14', '24', '18'), 'B',
     'Multiplication happens before addition.'),
    ('17 // 5', ('3.4', '2', '4', '3'), 'D',
     'Floor division rounds the quotient down.'),
    ('"Python"[1:4]', ('yth', 'Pyt', 'ytho', 'tho'), 'A',
     'The slice starts at index 1 and stops before index 4.'),
    ('bool("False")', ('False', 'None', 'True', 'TypeError'), 'C',
     'Every non-empty string is truthy, including "False".'),
    ('list(range(2, 8, 2))', ('[2, 4, 6, 8]', '[2, 4, 6]', '[4, 6]', '[2, 8]'), 'B',
     'Start at 2 and step by 2. The stop value 8 is excluded.'),
]


def main():
    print('Python Quick Quiz | Predict the output')
    score = 0
    for number, (expression, choices, key, reason) in enumerate(QUESTIONS, 1):
        print(f'\n{number}/{len(QUESTIONS)}  print({expression})')
        answers = dict(zip('ABCD', choices))
        for letter, value in answers.items():
            print(f'  {letter}) {value}')
        while True:
            guess = input('Your answer (A-D): ').strip().upper()
            if guess in answers:
                break
            print('Enter one letter from A to D.')
        if guess == key:
            score += 1
            print('Correct!')
        else:
            print(f'Correct answer: {key}) {answers[key]}')
        print(reason)
    print(f'\nFinal score: {score}/{len(QUESTIONS)}')


if __name__ == '__main__':
    main()
