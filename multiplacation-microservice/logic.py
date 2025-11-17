def calculate_result(part: list, sign: str) -> str:
    i = 1
    result = float(part[0])
    while i < (len(part)-2):
        if sign == "-":
            result -= float(part[i])
        elif sign == "/":
            result /= float(part[i])
        elif sign == "*":
            result *= float(part[i])
        elif sign == "+":
            result += float(part[i])
        i += 1
    return str(result)

def search_adress(mark: str, base_url: str) -> str:
    if mark == "/":
        address = "/divide"
        port = ":5002"
    elif mark == "*":
        address = "/multiplication"
        port = ":5003"
    elif mark == "+":
        address = "/add"
        port = ":5001"
    elif mark == "-":
        address = "/substraction"
        port = ":5005"
    
    url = base_url+port+address

    return url

def place_result(expression: list, result: str, mark: str) -> list:
    i, j = 0, 0
    while i < len(expression)-1:
        if mark in expression[i]:
            break
        else:
            i+=1
    while j < len(expression[i])-1:
        if expression[i][j] == mark:
            expression[i][j] = result
            break
        else:
            j+=1
    return expression