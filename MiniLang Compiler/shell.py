from minilang.run import run

while True:
    text = input('minilang > ')

    if text.strip() == '':
        continue

    result, error = run(text)

    if error:
        if hasattr(error, "as_string"):
            print(error.as_string())
        else:
            print(error)
    else:
        print(result)