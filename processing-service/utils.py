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
    temp2 = operation[:k] + "x" + operation[j+1:]
    return temp, temp2
    
 
def atomic_operation(operation: str, operators: str) -> tuple[list, str]:
    result = []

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
            chain.append(op)
            operation = operation[:j+1] + "x" + operation[k:]

            result.append(chain)
            i = j + 2
        else:
            i += 1

    return result, operation

def temp_result(expression:str):
    result, new_op = atomic_operation(expression, "/*")
    temp, _ = atomic_operation(new_op, "+-")
    result.extend(temp)
    return result

    
def form_result_list(expression: str) -> list:
    result = []
    if "(" in expression:
        exp1, exp2 = seporate_operation(expression)
        result.extend(temp_result(exp1))
        result.extend(temp_result(exp2))
    else:
        result.extend(temp_result(expression))
    return result