from sqlalchemy import Column, Integer, String, Float
from database import Base

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)      # Jaise: Chai, Petrol
    amount = Column(Float)      # 20, 500
    category = Column(String)   # Food, Travel