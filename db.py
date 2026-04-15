import mysql.connector as sql
import os
from dotenv import load_dotenv
load_dotenv()

class Database:
    def __init__(self):

        self.conn = sql.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            database=os.getenv("DB_NAME"),
        )
        self.cursor = self.conn.cursor()
        print("connected securely to Aiven")
        
        self.cursor.execute(f"""CREATE TABLE IF NOT EXISTS predictions(
                            id INTEGER PRIMARY KEY AUTO_INCREMENT,
                            Gender VARCHAR(10),
                            Married VARCHAR(10),
                            Dependents VARCHAR(10),
                            Education VARCHAR(20),
                            Self_Employed VARCHAR(10),
                            Loan_Amount FLOAT ,
                            Loan_Amount_Term INT,
                            Credit_History FLOAT,
                            Property_Area VARCHAR(20),
                            Family_Income FLOAT ,
                            Loan_Status VARCHAR(10))""")

        self.cursor.execute("""create table if not exists user_data (
                            user_id int auto_increment primary key,
                            name varchar(50),
                            email_id varchar(100) unique,
                            phone_no VARCHAR(15) unique,
                            password varchar(200))
                            """)
        print("Tables created")           
        
    def save_predictions(self, Gender, Married, Dependents, Education, Self_Employed, 
                               Loan_Amount, Loan_Amount_Term, Credit_History, Property_Area, 
                                Family_Income, Loan_Status ):
        
                query = """
                        INSERT INTO predictions(Gender, Married, Dependents, Education, Self_Employed, 
                                    Loan_Amount, Loan_Amount_Term, Credit_History, Property_Area, 
                                        Family_Income, Loan_Status)
                        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                        """
                
                self.cursor.execute(query,(Gender, Married, Dependents, Education, Self_Employed, 
                                    Loan_Amount, Loan_Amount_Term, Credit_History, Property_Area, 
                                        Family_Income, Loan_Status))
                self.conn.commit() 


    def save_users(self, name, email_id, phone_no, password):
        query = """insert into user_data (name, email_id, phone_no, password)
        values (%s, %s, %s, %s)"""
        self.cursor.execute(query, (name, email_id, phone_no, password))
        self.conn.commit()