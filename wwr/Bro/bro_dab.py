def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    for value in kwargs.values():
        print(value, end=" ")    

shipping_label("Dr.", "Juliet", "Dabrat", "II",
               street="123 Augstine St.",
               apt="235",
               city="Murein",
               state="Gylxine",
               zip="54321")    
