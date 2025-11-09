from tkinter import *

root = Tk()

root.title('RamaScript Billing App')
root.geometry('1270x685')
root.iconbitmap('icon.ico')

headingLabel = Label(root,text='RamaScript Billing App',
                     font=('Times New Roman', 32,'bold'),
                     bg='gray20',fg='red',border=12,relief=GROOVE)
headingLabel.pack(fill=X)

customer_details_frame = LabelFrame(root,text='Customer Details',
                     font=('Times New Roman', 14,'bold'),
                     bg='gray20',fg='red',border=8,relief=GROOVE)
customer_details_frame.pack(fill=X)

nameLabel = Label(customer_details_frame,text='Name',font=('Times New Roman', 14,'bold'),fg='white',bg='gray20')
nameLabel.grid(row=0,column=0,padx=20)

nameEntry = Entry(customer_details_frame,font=('arial',15),bd=7,width=18)
nameEntry.grid(row=0,column=1,padx=8)

phoneLabel = Label(customer_details_frame,text='Phone Number',font=('Times New Roman', 14,'bold'),fg='white',bg='gray20')
phoneLabel.grid(row=0,column=2,padx=20,pady=2)

phoneEntry = Entry(customer_details_frame,font=('arial',15),bd=7,width=18)
phoneEntry.grid(row=0,column=3,padx=8)

billnumberLabel = Label(customer_details_frame,text='Bill Number',font=('Times New Roman', 14,'bold'),fg='white',bg='gray20')
billnumberLabel.grid(row=0,column=4,padx=20,pady=2)

billnumberEntry = Entry(customer_details_frame,font=('arial',15),bd=7,width=18)
billnumberEntry.grid(row=0,column=5,padx=8)

searchButton = Button(customer_details_frame,text='SEARCH',font=('arial',12,'bold'),bd=7,width=10)
searchButton.grid(row=0,column=6,padx=20,pady=8)

productsFrame = Frame(root)
productsFrame.pack()

cosmaticsFrame = LabelFrame(productsFrame,text='Cosmetics',
                            font=('Times New Roman', 14,'bold'),
                            bg='gray20',fg='red',border=8,relief=GROOVE)
cosmaticsFrame.grid(row=0,column=0)

bathsoapLable = Label(cosmaticsFrame,text='Bath Soap',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
bathsoapLable.grid(row=0,column=0,pady=6,padx=10,sticky='w')

bathsoapEntry = Entry(cosmaticsFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
bathsoapEntry.grid(row=0,column=1,pady=6,padx=10)

facecreamLable = Label(cosmaticsFrame,text='Face Cream',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
facecreamLable.grid(row=1,column=0,pady=6,padx=10,sticky='w')

facecreamEntry = Entry(cosmaticsFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
facecreamEntry.grid(row=1,column=1,pady=6,padx=10)

facewashLable = Label(cosmaticsFrame,text='Face Wash',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
facewashLable.grid(row=2,column=0,pady=6,padx=10,sticky='w')

facewashEntry = Entry(cosmaticsFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
facewashEntry.grid(row=2,column=1,pady=6,padx=10,sticky='w')

hairsprayLable = Label(cosmaticsFrame,text='Hair Spray',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
hairsprayLable.grid(row=3,column=0,pady=6,padx=10,sticky='w')

hairsprayEntry = Entry(cosmaticsFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
hairsprayEntry.grid(row=3,column=1,pady=6,padx=10)

hairgelLable = Label(cosmaticsFrame,text='Hair Gel',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
hairgelLable.grid(row=4,column=0,pady=6,padx=10,sticky='w')

hairgelEntry = Entry(cosmaticsFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
hairgelEntry.grid(row=4,column=1,pady=6,padx=10)

bodylotionLable = Label(cosmaticsFrame,text='Body Lotion',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
bodylotionLable.grid(row=5,column=0,pady=6,padx=10,sticky='w')

bodylotionEntry = Entry(cosmaticsFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
bodylotionEntry.grid(row=5,column=1,pady=6,padx=10)

groceryFrame = LabelFrame(productsFrame,text='Grocery',
                            font=('Times New Roman', 14,'bold'),
                            bg='gray20',fg='red',border=8,relief=GROOVE)
groceryFrame.grid(row=0,column=1)

riceLable = Label(groceryFrame,text='Rice',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
riceLable.grid(row=0,column=0,pady=6,padx=10,sticky='w')

riceEntry = Entry(groceryFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
riceEntry.grid(row=0,column=1,pady=6,padx=10)

oilLable = Label(groceryFrame,text='Oil',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
oilLable.grid(row=1,column=0,pady=6,padx=10,sticky='w')

oilEntry = Entry(groceryFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
oilEntry.grid(row=1,column=1,pady=6,padx=10)

daalLable = Label(groceryFrame,text='Daal',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
daalLable.grid(row=2,column=0,pady=6,padx=10,sticky='w')

daalEntry = Entry(groceryFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
daalEntry.grid(row=2,column=1,pady=6,padx=10)

wheatLable = Label(groceryFrame,text='Wheat',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
wheatLable.grid(row=3,column=0,pady=6,padx=10,sticky='w')

wheatEntry = Entry(groceryFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
wheatEntry.grid(row=3,column=1,pady=6,padx=10)

sugarLable = Label(groceryFrame,text='Sugar',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
sugarLable.grid(row=4,column=0,pady=6,padx=10,sticky='w')

sugarEntry = Entry(groceryFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
sugarEntry.grid(row=4,column=1,pady=6,padx=10)

teaLable = Label(groceryFrame,text='Tea',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
teaLable.grid(row=5,column=0,pady=6,padx=10,sticky='w')

teaEntry = Entry(groceryFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
teaEntry.grid(row=5,column=1,pady=6,padx=10)

drinksFrame = LabelFrame(productsFrame,text='Cold Drinks',
                            font=('Times New Roman', 14,'bold'),
                            bg='gray20',fg='red',border=8,relief=GROOVE)
drinksFrame.grid(row=0,column=2)

mazaLable = Label(drinksFrame,text='Maza',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
mazaLable.grid(row=0,column=0,pady=6,padx=10,sticky='w')

mazaEntry = Entry(drinksFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
mazaEntry.grid(row=0,column=1,pady=6,padx=10)

pepsiLable = Label(drinksFrame,text='Pepsi',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
pepsiLable.grid(row=1,column=0,pady=6,padx=10,sticky='w')

pepsiEntry = Entry(drinksFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
pepsiEntry.grid(row=1,column=1,pady=6,padx=10)

spriteLable = Label(drinksFrame,text='Sprite',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
spriteLable.grid(row=2,column=0,pady=6,padx=10,sticky='w')

spriteEntry = Entry(drinksFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
spriteEntry.grid(row=2,column=1,pady=6,padx=10)

DewLable = Label(drinksFrame,text='Dew',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
DewLable.grid(row=3,column=0,pady=6,padx=10,sticky='w')

DewEntry = Entry(drinksFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
DewEntry.grid(row=3,column=1,pady=6,padx=10)

cocacolaLable = Label(drinksFrame,text='Coca cola',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
cocacolaLable.grid(row=4,column=0,pady=6,padx=10,sticky='w')

cocacolaEntry = Entry(drinksFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
cocacolaEntry.grid(row=4,column=1,pady=6,padx=10)

frootiLable = Label(drinksFrame,text='Frooti',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
frootiLable.grid(row=5,column=0,pady=6,padx=10,sticky='w')

frootiEntry = Entry(drinksFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
frootiEntry.grid(row=5,column=1,pady=6,padx=10)

billFrame = Frame(productsFrame,bd=8,relief=GROOVE)
billFrame.grid(row=0,column=3,padx=10)

billareaLabel = Label(billFrame,text='Bill Area',
                      font=('Times New Roman', 14,'bold'),
                      bd=8,relief=GROOVE)
billareaLabel.pack(fill=X)

scrollbar = Scrollbar(billFrame,orient=VERTICAL)
scrollbar.pack(side=RIGHT,fill=Y)

textArea = Text(billFrame,height=18,width=52,yscrollcommand=scrollbar.set)
textArea.pack()

scrollbar.config(command=textArea.yview)

billmenuFrame = LabelFrame(root,text='Bill Menu',
                            font=('Times New Roman', 14,'bold'),
                            bg='gray20',fg='red',border=8,relief=GROOVE)
billmenuFrame.pack()

cosmeticpriceLable = Label(billmenuFrame,text='Cosmatic Price',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
cosmeticpriceLable.grid(row=0,column=0,pady=6,padx=10,sticky='w')

cosmeticpriceEntry = Entry(billmenuFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
cosmeticpriceEntry.grid(row=0,column=1,pady=6,padx=10)

grocerypriceLable = Label(billmenuFrame,text='Grocery Price',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
grocerypriceLable.grid(row=1,column=0,pady=6,padx=10,sticky='w')

grocerypriceEntry = Entry(billmenuFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
grocerypriceEntry.grid(row=1,column=1,pady=6,padx=10)

drinkspriceLable = Label(billmenuFrame,text='Cold Drinks Price',font=('Times New Roman', 14,'bold'),
                      fg='white',bg='gray20')
drinkspriceLable.grid(row=2,column=0,pady=6,padx=10,sticky='w')

drinkspriceEntry = Entry(billmenuFrame,font=('Times New Roman', 14,'bold'),width=10,bd=5)
drinkspriceEntry.grid(row=2,column=1,pady=6,padx=10)





























































root.mainloop()