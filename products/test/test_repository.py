import pytest

from products.repositories.products import (
    Product,
    ProductRepository,
    )
from products.models import Category



@pytest.fixture
def product():
    return Product(
        name="Fake Product",
        price=float(100.0),
        stock=10
    )


@pytest.mark.django_db #Crea una base de datos temporal para las pruebas
def test_get_all_with_db_empty():
    products = ProductRepository.get_all()
    assert len(products) == 0, "La lista de productos no debe estar vacía"

    Product.objects.create(
        name="Producto_test",
        price=float(100.0),
        stock=10
        )
    
    Product.objects.create(
        name="Producto_test",
        price=float(100.0),
        stock=10
        )


@pytest.mark.django_db #Crea una base de datos temporal para las pruebas
def test_create():
    category = Category.objects.create( name="test_categotia" )

    name = "Producto_test"
    price = 152
    stock = 10

    product = ProductRepository.create(
        name=name,
        price=price,
        stock=stock,
    )
    assert Product.objects.first() == product
    assert product.name == name
    

@pytest.mark.django_db #Crea una base de datos temporal para las pruebas
def test_create_with_category():
    category = Category.objects.create( name="test_categotia" )

    name = "Producto_test"
    price = 152
    stock = 10

    product = ProductRepository.create(
        name=name,
        price=price,
        stock=stock,
        category=category,
    )
    assert Product.objects.first() == product
    assert product.name == name
    


@pytest.mark.django_db #Crea una base de datos temporal para las pruebas
def test_delete(product):
    product_1 = Product.objects.create(
        name="Producto_test",
        price=float(100.0),
        stock=10
    )

    product_2 = Product.objects.create(
        name="Producto_test2",
        price=float(100.0),
        stock=10
    )

    ProductRepository.delete(product_1)
    products = ProductRepository.get_all()
    assert len(products) == 1
    assert products.last() == product_2

