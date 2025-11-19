import os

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

def search_adress(mark: str) -> str:
    if mark == "/":
        address = "/divide"
        base_url = os.getenv("DIV_SERVICE")
        port = ":5002"
    elif mark == "*":
        address = "/multiplication"
        base_url = os.getenv("MULT_SERVICE")
        port = ":5003"
    elif mark == "+":
        address = "/add"
        base_url = os.getenv("ADD_SERVICE")
        port = ":5001"
    elif mark == "-":
        address = "/substraction"
        base_url = os.getenv("SUB_SERVICE")
        port = ":5005"
    
    url = f'http://{base_url}{port}{address}'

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