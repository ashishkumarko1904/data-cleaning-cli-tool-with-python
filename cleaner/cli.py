import typer
from typing_extensions import Annotated
import pandas as pd
import os

def delete_col(df,d_column):
    for item in d_column:
        df = df.drop(columns = item)
    return df
    
def replace_col_value(df,clm_name,val,to_val,datatype):
    if datatype == 'int':
        val = int(val)
        to_val = int(to_val)
    elif datatype == 'str':
        val = str(val)
        to_val = str(val)
    elif datatype == 'float':
        val = float(val)
        to_val = float(val)
    elif datatype == 'bool':
        val = bool(val)
        to_val = bool(val)
    else:
        print("invalid data type")  
        return df    
    
    if clm_name not in df.columns:
        print("invalid coluumn name")
        return df
    
    df[clm_name] = df[clm_name].replace(val,to_val)
    print("*********************\n*******************\n after replacement \n",df[clm_name])
    return df
          
        

def evaluate(df):
    print(" \n columns in the table are: \n \n",df.columns)
    print("***your data*** \n \n \n",df)
    duplicate = typer.confirm("proceed deleting duplicate rows [y/n]")
    if duplicate:
        print("************************\nduplicate rows found",df[df.duplicated()])
        print("\n **********************\n")
        df = df.drop_duplicates()
        print("after deleting duplicated rows \n \n",df)
    print("SELECT UNWNATED COLUMNS TO DELETE")
    print("current columns: \n",df.columns)
    print("shape:\t",df.shape)
    num = int(input("enter total number of columns to be deleted: \t"))
    d_column = []
    if num:
        for i in range(num):
            name = input("enter column name(one at a time): \t")
            d_column.append(name)
        print(d_column)    
    if d_column:
        df = delete_col(df,d_column)
        print("************\n********************\n****************\n AFTER COLUMN DELETION",df)
    
    replace = typer.confirm("do you want to repalce a certain value from an entire column with something[y/n]")
    if replace:
        c_name = input("enter column name:\t")
        val = input("enter the value from to be replaced")
        to_val = input("enter the value to which we should replace")
        datatype = input("enter the value data type(required type) int ,float ,str,bool")
        df = replace_col_value(df,c_name,val,to_val,datatype)
    
    nulls = typer.confirm("do  you want to drop \n 1.rows with a null values in a certain column \n 2.drop all rows with null values in any column [y/n]")
    if nulls:
        flag = int(input("choose an option \n 1.drop rows with null values in a certain column\n 2.drop all rows with null values in any column "))
        if flag == 1:
            print("columns: ",df.columns)
            col = input("enter column name")
            if col in df.columns:
                df = df.dropna(subset=[col])
            print("after removing nulls ",df)
        elif flag == 2:
            df = df.dropna()
            print("after removing nulls\n",df)
        else:
            print("plz select correct option")
    
    x = typer.confirm("replace  nan values to blanck?[y/n]")
    if x:
        df = df.fillna('')
    
    generate_file = typer.confirm("generate output file: [y/n]")
    df.to_csv('output.csv')
    
    
        
        
app = typer.Typer()

@app.command()
def analyze(file:Annotated[str,typer.Argument(help="please provide the file path")]="no_path_provided.txt"):
    ext = os.path.splitext(file)[1].lower()
    if ext == ".csv":
        df = pd.read_csv(file)
        evaluate(df)
    elif ext in [".xls", ".xlsx"]:
        df = pd.read_excel(file)
        print(df)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    

    


@app.command()
def toolhelp():
    print("this is tool for cleaning data from csv files and make it analysis ready")
    
    
    
if __name__ == "__main__":
    app()