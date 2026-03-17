from csv import DictReader

class TransactionAnalyser:

    def __init__(self):

        fr=open("oops\\bank_analyser\\bank_transactions_500_records.csv")

        self.transaction=list(DictReader(fr))

        print(len(self.transaction),"records found")

    def debit_transaction(self):

        for t in self.transaction:#t={id:,name:,type:,amount}

            if t.get("type")=="debit":

                print(t)

    def credit_transaction(self):

        for t in self.transaction:

            if t.get("type")=="credit":

                print(t)

    def high_value(self):

        for t in self.transaction:

            maxvalue=max(self.transaction,key=lambda t:t.get("amount"))

            print(maxvalue)

            break

    def high_credit(self):

        for t in self.transaction:

            maxcredit=max(self.transaction ,key=lambda t:t.get("type")=="credit")

            print(maxcredit)

            break

    def high_debit(self):

        for t in self.transaction:

            maxdebit=max(self.transaction,key=lambda t:t.get("type")=="dedit")

            print(maxdebit)

            break

             

# analysis=TransactionAnalyser()
# analysis.debit_transaction()

# analysis.credit_transaction()
# 
analysis=TransactionAnalyser()

analysis.high_credit()

analysis.high_debit()

#credit transaction
#high value transaction
#highest credit transaction
#highest debit transaction   