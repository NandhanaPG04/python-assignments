create database RetailBusinessDB;
use RetailBusinessDB;

create table  customers (
    customerid int primary key,
    customername varchar(100),
    email varchar(100),
    city varchar(50)
);

create table  products (
    productid int primary key,
    productname varchar(100),
    category varchar(50),
    price decimal(10,2),
    stock int
);
create table orders (
    orderid int primary key,
    customerid int,
    orderdate date,
    foreign key(customerid)
	references customers(customerid)
);
create table orderdetails (
    detailid int primary key,
    orderid int,
    productid int,
    quantity int,
    foreign key(orderid)
    references orders(orderid),
    foreign key(productid)
    references products(productid)
);
show tables;
insert into customers values
(1, 'Arun', 'arun@gmail.com', 'Kochi'),
(2, 'Anjali', 'anjali@gmail.com', 'Trivandrum'),
(3, 'Rahul', 'rahul@gmail.com', 'Kollam'),
(4, 'Meera', 'meera@gmail.com', 'Kochi'),
(5, 'Akhil', 'akhil@gmail.com', 'Thrissur');

insert into products values
(101, 'Laptop', 'Electronics', 45000, 10),
(102, 'Mobile', 'Electronics', 20000, 15),
(103, 'Keyboard', 'Accessories', 1000, 30),
(104, 'Mouse', 'Accessories', 500, 40),
(105, 'Headphones', 'Electronics', 1500, 20);

insert into orders values
(201, 1, '2026-11-01'),
(202, 2, '2026-11-02'),
(203, 3, '2026-11-03'),
(204, 1, '2026-11-05'),
(205, 4, '2026-11-06');

insert into orderdetails values
(1, 201, 101, 1),
(2, 201, 103, 2),
(3, 202, 102, 1),
(4, 203, 104, 3),
(5, 204, 105, 2),
(6, 205, 103, 1);

select * from customers;

select * from products;

select * from orders;

select * from orderdetails;

select productname, category, price
from products;

select
    customers.customername,
    orders.orderid,
    orders.orderdate
from customers
join orders
on customers.customerid = orders.customerid;

select
    customers.customername,
    products.productname,
    orderdetails.quantity,
    products.price,
    (orderdetails.quantity * products.price)
    as totalamount
from customers
join orders
on customers.customerid = orders.customerid
join orderdetails
on orders.orderid = orderdetails.orderid
join products
on orderdetails.productid = products.productid;

select
    sum(orderdetails.quantity * products.price)
    as totalsales
from orderdetails
join products
on orderdetails.productid = products.productid;

select
    customers.customername,
    sum(orderdetails.quantity * products.price)
    as totalsales
from customers
join orders
on customers.customerid = orders.customerid
join orderdetails
on orders.orderid = orderdetails.orderid
join products
on orderdetails.productid = products.productid
group by customers.customername;

select * from products
order by price desc
limit 1;

select * from products where stock < 20;
create view SalesReport as
select
    customers.customername,
    products.productname,
    orderdetails.quantity,
    products.price,
    (orderdetails.quantity * products.price) as totalamount
from customers
join orders
on customers.customerid = orders.customerid
join orderdetails
on orders.orderid = orderdetails.orderid
join products
on orderdetails.productid = products.productid;
select * from SalesReport;
create view ProductReport as
select
    productname,
    category,
    price,
    stock
from products;
select * from ProductReport;

DELIMITER //
create procedure GetCustomers()
begin
    select * from customers;
end //
DELIMITER ;
CALL GetCustomers();

DELIMITER //
create procedure GetProducts()
begin
    select * from products;
end //
DELIMITER ;
call GetProducts();

DELIMITER //

create procedure GetCustomerOrders()
begin
    select
        customers.customername,
        orders.orderid,
        orders.orderdate
    from customers
    join orders
    on customers.customerid = orders.customerid;
end //
DELIMITER ;
call GetCustomerOrders();

DELIMITER //
create function CalculateTotal(
    quantity int,
    price decimal(10,2)
)
returns decimal(10,2)
deterministic
begin
    return quantity * price;
end //
DELIMITER ;
select CalculateTotal(2, 1000);

DELIMITER //
create function CalculateDiscount(
    price decimal(10,2)
)
returns decimal(10,2)
deterministic
begin
    return price * 0.10;
end //
DELIMITER ;
select CalculateDiscount(1000);