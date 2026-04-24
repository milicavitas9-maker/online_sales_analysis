# online_sales_analysis

Ovaj projekat predstavlja jednostavan Python sistem za upravljanje proizvodima i korpom kupca.

## Funkcionalnosti

- dodavanje proizvoda
- prikaz svih proizvoda
- ažuriranje količine proizvoda
- uklanjanje proizvoda po imenu
- dodavanje proizvoda u korpu
- prikaz sadržaja korpe
- računanje ukupne vrednosti korpe

## Klase

### Product

Klasa Product predstavlja jedan proizvod.

Atributi:
- name
- price
- quantity

Metode:
- display_info()
- update_quantity()

### ProductManager

Klasa ProductManager upravlja listom dostupnih proizvoda.

Metode:
- add_product()
- display_products()
- total_inventory_value()
- remove_product()

### Cart

Klasa Cart upravlja korpom kupca.

Atribut:
- cart_items

Metode:
- add_to_cart()
- calculate_total()
- display_cart()