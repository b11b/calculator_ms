import psycopg2

def sql_connect():
    conn = psycopg2.connect(
        dbname="calculator",
        user="calc_user",
        password="gfhjkm1",
        host="localhost",
        port=5433
    )

    cursor = conn.cursor()
    return cursor, conn

def sql_insert(cursor, conn, full_expression: str):
    sql_query = f"insert into calculate_history (id_user, expression) values (1, '{full_expression}');"

    try: 
        cursor.execute(sql_query)
        conn.commit()
        print("Sucsess")
    except Exception as e:
        print(f'Failed by reason: {e}')
    
    finally:
        cursor.close()
        conn.close()

def sql_select(cursor, conn, user_id: int):
    sql_query  = f"select expression from calculate_history where id_user = {user_id};"

    try: 
        cursor.execute(sql_query)
        conn.commit()
        rows = cursor.fetchall()   
        temp = []
        for row in rows:
            collect = row[0]
            temp.append(collect)
        return temp
    except Exception as e:
        print(f'Failed by reason: {e}')
    
    finally:
        cursor.close()
        conn.close()

def make_dict(list_expression: list):
    history = {}
    i=0
    for exp in list_expression:
        history[f"key{i}"] = exp
        i+=1
    return history

