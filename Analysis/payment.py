from Sales import df , pd
payment_count = df["Payment_Method"].value_counts()
Payment_category = df.groupby("Payment_Method")["Revenue"].sum()
print("="*100)
print("Payment counts :- \n",payment_count)
print (Payment_category)
print("most used payment method :-", Payment_category.idxmax())
print("="*100)