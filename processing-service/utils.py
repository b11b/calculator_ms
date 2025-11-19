import os

def seporate_operation(operation: str) -> tuple[str,str]:
    i=0
    k=0
    j=0
    while i < len(operation)-1:
        i+=1
        if operation[i] == "(":
            k=i
        elif operation[i]==")":
            j=i
    temp = operation[k+1:j]
    temp2 = operation[:k] + "x_reserved" + operation[j+1:]
    return temp, temp2
    
 
def atomic_operation(operation: str, operators: str, var_counter_start: int) -> tuple[list, str, int]:
    result = []
    i = 0
    var_counter = var_counter_start

    i = 0
    while i < len(operation):
        if operation[i] in operators:
            op = operation[i]

            left = ""
            j = i - 1
            while j >= 0 and (operation[j].isdigit() or operation[j] == 'x'):
                left = operation[j] + left
                j -= 1
            chain = [left] 

            k=i

            while k < len(operation):
                if operation[k] != op:
                    break
            
                right = ""
                m = k + 1
                while m < len(operation) and (operation[m].isdigit() or operation[m] == 'x'):
                    right += operation[m]
                    m += 1

                chain.append(right)
                k = m

            x_var = f'x{var_counter}'
            var_counter +=1
            chain.append(op)
            chain.append(x_var)
            operation = operation[:j+1] + x_var + operation[k:]

            result.append(chain)
            i = j + 2
        else:
            i += 1

    return result, operation, var_counter


def temp_result(expression: str, var_counter_start: int):
    result, new_op, var_counter = atomic_operation(expression, "/*", var_counter_start)
    temp, _, var_counter = atomic_operation(new_op, "+-", var_counter)

    result.extend(temp)
    return result, var_counter

    
def form_result_list(expression: str) -> list:
    result = []
    var_counter = 1

    if "(" in expression:
        exp1, exp2= seporate_operation(expression)

        temp1, var_counter = temp_result(exp1, var_counter)
        result.extend(temp1)

        var_counter -= 1
        change_x = f"x{var_counter}"
        var_counter += 1

        exp2_final = exp2.replace("x_reserved", change_x)

        temp2, var_counter = temp_result(exp2_final, var_counter)
        result.extend(temp2)
    else:
        res, _ = temp_result(expression, var_counter)
        result.extend(res)

    return result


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