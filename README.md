Descriere generala:
Aplicatie Flask simpla pentru un magazin online de sneakers (fake-uri). Include login, cos de cumparaturi si checkout. Ruleaza containerizat cu Docker.

Observatii:
Rularea cu Docker trebuie rulat doar cu sudo


Structura paginilor:
base.html
Contine designul general (navbar, titlu, footer)
Navbar cu link-uri catre produse, cos, login/logout
Afiseaza numele utilizatorului daca e logat

products.html
Lista de produse (fake sneakers)
Fiecare produs are: poza, nume, pret, buton "Add to cart"

cart.html
Afiseaza toate produsele adaugate in cos
Fiecare produs are cantitate si optiune "Sterge"
In dreptul fiecarui produs se actualizeaza suma preturilor, daca produsul a fost adaugat de mai multe ori

checkout.html
Formular pentru plasarea comenzii: nume, email, telefon, adresa, metoda de plata (cash/card)
Buton "Trimite comanda"
Disponibil doar daca esti logat

login.html
Formular de autentificare (doar username)
Accepta useri predefiniti

contact.html
Pagina goala pentru demonstratie (optional)

Functionalitati:
Login cu useri predefiniti: ana, mihai
Cos de cumparaturi salvat in sesiune
Plasare comanda => golire cos
Verificare autentificare pentru acces la checkout
Interfata responsive cu Bootstrap

Librarii si tehnologii:
Flask
Jinja2
Bootstrap
Docker

