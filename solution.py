import pandas

def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    #checking if the name has only letters or _
    A = ord('A')
    Alph = [chr(i) for i in range(A,A+26)]
    a=ord('a')
    alph=[chr(i) for i in range(a,a+26)]
    Alph.extend(alph)
    Alph.append("_")

    if not all(ch in Alph for ch in new_column):
        raise ValueError("Invalid symbol in new column name")
    
    #creating dictionary with columns' names and values
    variables = {variable_name: variable_value for variable_name, variable_value in df.items()}
    #performing the operation
    tmp = df
    tmp[new_column] = eval(role,{"__builtins__":{}}, variables)
    return pandas.DataFrame(tmp)
