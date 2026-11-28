"""Small synthetic codebases for release 1.1's tests (docs/any-legacy.md, section 7): a Java web application, a .NET one,
a PHP one, a batch-only one, a mixed one and a mainframe one. Written for the tests, with no code taken from anyone."""
from __future__ import annotations

from pathlib import Path

from tests.design.test_flow import CSD, MENU, MENU_TABLE, SIGNON, bms

JAVA_WEB = {
    "pom.xml": "<project><modelVersion>4.0.0</modelVersion><artifactId>shop</artifactId></project>\n",
    "src/main/java/org/demo/shop/web/OrderController.java": """package org.demo.shop.web;

import org.demo.shop.model.Order;
import org.demo.shop.service.OrderService;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.*;

@Controller
@RequestMapping("/orders")
public class OrderController {
    private final OrderService service;

    public OrderController(OrderService service) {
        this.service = service;
    }

    @GetMapping
    public String list(org.springframework.ui.Model model) {
        model.addAttribute("orders", service.all());
        return "orders/list";
    }

    @GetMapping("/new")
    public String form() {
        return "orders/new";
    }

    @PostMapping("/new")
    public String create(@RequestParam String customer, @RequestParam int quantity) {
        if (quantity <= 0) {
            return "redirect:/orders/new?error=quantity";
        }
        service.place(customer, quantity);
        return "redirect:/orders";
    }
}
""",
    "src/main/java/org/demo/shop/service/OrderService.java": """package org.demo.shop.service;

import java.math.BigDecimal;
import java.util.List;
import org.demo.shop.model.Order;

public class OrderService {
    static final BigDecimal UNIT_PRICE = new BigDecimal("12.50");
    static final BigDecimal DISCOUNT_FROM = new BigDecimal("100.00");

    public BigDecimal total(int quantity) {
        BigDecimal total = UNIT_PRICE.multiply(BigDecimal.valueOf(quantity));
        if (total.compareTo(DISCOUNT_FROM) > 0) {
            total = total.multiply(new BigDecimal("0.90"));
        }
        return total;
    }

    public Order place(String customer, int quantity) {
        if (customer == null || customer.isBlank()) {
            throw new IllegalArgumentException("A customer is required");
        }
        return new Order(customer, quantity, total(quantity));
    }

    public List<Order> all() {
        return List.of();
    }
}
""",
    "src/main/java/org/demo/shop/model/Order.java": """package org.demo.shop.model;

import java.math.BigDecimal;
import javax.persistence.*;

@Entity
@Table(name = "ORDERS")
public class Order {
    @Id @GeneratedValue
    private Long id;
    @Column(nullable = false, length = 40)
    private String customer;
    private int quantity;
    private BigDecimal total;

    protected Order() {}

    public Order(String customer, int quantity, BigDecimal total) {
        this.customer = customer;
        this.quantity = quantity;
        this.total = total;
    }
}
""",
    "src/main/java/org/demo/shop/jobs/NightlyReport.java": """package org.demo.shop.jobs;

import org.springframework.scheduling.annotation.Scheduled;

public class NightlyReport {
    @Scheduled(cron = "0 0 2 * * *")
    public void run() {
        System.out.println("orders report");
    }
}
""",
    "src/main/webapp/WEB-INF/jsp/orders/list.jsp": """<%@ page contentType="text/html" %>
<html><body>
<h1>Orders</h1>
<table>
<c:forEach items="${orders}" var="o"><tr><td>${o.customer}</td><td>${o.quantity}</td><td>${o.total}</td></tr></c:forEach>
</table>
<a href="/orders/new">New order</a>
</body></html>
""",
    "src/main/webapp/WEB-INF/jsp/orders/new.jsp": """<%@ page contentType="text/html" %>
<html><body>
<form action="/orders/new" method="post">
  <label>Customer <input name="customer" required maxlength="40"></label>
  <label>Quantity <input name="quantity" type="number" min="1"></label>
  <button type="submit">Place order</button>
</form>
<a href="/orders">Back</a>
</body></html>
""",
    "src/main/resources/schema.sql": "CREATE TABLE ORDERS (\n  ID BIGINT PRIMARY KEY,\n  CUSTOMER VARCHAR(40) NOT NULL,\n  QUANTITY INT,\n  TOTAL DECIMAL(10,2)\n);\n",
    "src/main/webapp/js/vendor/jquery.min.js": "!function(e){" + "var a=1;" * 4000 + "}(window);\n",
}

DOTNET = {
    "Shop/Shop.csproj": "<Project Sdk=\"Microsoft.NET.Sdk.Web\"><PropertyGroup><TargetFramework>net48</TargetFramework></PropertyGroup></Project>\n",
    "Shop/Web.config": "<configuration><system.web><compilation targetFramework=\"4.8\" /></system.web></configuration>\n",
    "Shop/App_Start/RouteConfig.cs": """using System.Web.Mvc;
using System.Web.Routing;

namespace Shop
{
    public class RouteConfig
    {
        public static void RegisterRoutes(RouteCollection routes)
        {
            routes.MapRoute("Default", "{controller}/{action}/{id}", new { controller = "Orders", action = "Index", id = UrlParameter.Optional });
        }
    }
}
""",
    "Shop/Controllers/OrdersController.cs": """using System.Linq;
using System.Web.Mvc;
using Shop.Data;
using Shop.Models;

namespace Shop.Controllers
{
    public class OrdersController : Controller
    {
        private readonly ShopContext db = new ShopContext();

        public ActionResult Index()
        {
            return View(db.Orders.ToList());
        }

        [HttpPost]
        public ActionResult Create(Order order)
        {
            if (order.Quantity <= 0)
            {
                ModelState.AddModelError("Quantity", "The quantity must be at least one");
                return View(order);
            }
            order.Total = order.Quantity * 12.50m;
            if (order.Total > 100m)
            {
                order.Total = order.Total * 0.90m;
            }
            db.Orders.Add(order);
            db.SaveChanges();
            return RedirectToAction("Index");
        }
    }
}
""",
    "Shop/Models/Order.cs": """using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace Shop.Models
{
    [Table("Orders")]
    public class Order
    {
        public int Id { get; set; }
        [Required, StringLength(40)]
        public string Customer { get; set; }
        public int Quantity { get; set; }
        public decimal Total { get; set; }
    }
}
""",
    "Shop/Data/ShopContext.cs": """using System.Data.Entity;
using Shop.Models;

namespace Shop.Data
{
    public class ShopContext : DbContext
    {
        public DbSet<Order> Orders { get; set; }
    }
}
""",
    "Shop/Views/Orders/Index.cshtml": """@model IEnumerable<Shop.Models.Order>
<h2>Orders</h2>
<table>
@foreach (var o in Model) { <tr><td>@o.Customer</td><td>@o.Quantity</td><td>@o.Total</td></tr> }
</table>
@Html.ActionLink("New order", "Create")
""",
    "Shop/Views/Orders/Create.cshtml": """@model Shop.Models.Order
@using (Html.BeginForm("Create", "Orders", FormMethod.Post))
{
    @Html.TextBoxFor(m => m.Customer)
    @Html.TextBoxFor(m => m.Quantity, new { type = "number", min = 1 })
    <button type="submit">Place order</button>
}
@Html.ActionLink("Back", "Index")
""",
    "Shop/Scripts/jquery-3.7.1.min.js": "!function(e){" + "var a=1;" * 4000 + "}(window);\n",
}

PHP = {
    "index.php": """<?php require 'includes/db.inc'; ?>
<html><body>
<h1>Orders</h1>
<form action="orders.php" method="post">
  <input name="customer" required maxlength="40">
  <input name="quantity" type="number" min="1">
  <button type="submit">Place order</button>
</form>
</body></html>
""",
    "orders.php": """<?php
require 'includes/db.inc';
$quantity = intval($_POST['quantity']);
if ($quantity <= 0) {
    header('Location: index.php?error=quantity');
    exit;
}
$total = $quantity * 12.50;
if ($total > 100) {
    $total = $total * 0.90;
}
save_order($_POST['customer'], $quantity, $total);
header('Location: index.php');
""",
    "includes/db.inc": """<?php
function save_order($customer, $quantity, $total) {
    $db = new PDO('sqlite:shop.db');
    $db->prepare('INSERT INTO orders (customer, quantity, total) VALUES (?, ?, ?)')->execute([$customer, $quantity, $total]);
}
""",
    "schema.sql": "CREATE TABLE orders (\n  id INTEGER PRIMARY KEY,\n  customer VARCHAR(40) NOT NULL,\n  quantity INT,\n  total DECIMAL(10,2)\n);\n",
}

BATCH = {
    "src/main/java/org/demo/billing/BillingJobConfig.java": """package org.demo.billing;

import org.springframework.batch.core.configuration.annotation.EnableBatchProcessing;
import org.springframework.context.annotation.Configuration;

@Configuration
@EnableBatchProcessing
public class BillingJobConfig {
    public static final String JOB = "monthlyBilling";

    public InvoiceProcessor processor() {
        return new InvoiceProcessor();
    }
}
""",
    "src/main/java/org/demo/billing/InvoiceProcessor.java": """package org.demo.billing;

import java.math.BigDecimal;

public class InvoiceProcessor {
    static final BigDecimal LATE_FEE = new BigDecimal("15.00");

    public BigDecimal amountDue(BigDecimal balance, int daysLate) {
        if (balance.signum() <= 0) {
            return BigDecimal.ZERO;
        }
        return daysLate > 30 ? balance.add(LATE_FEE) : balance;
    }
}
""",
    "src/main/resources/schema.sql": "CREATE TABLE INVOICE (\n  ID BIGINT PRIMARY KEY,\n  BALANCE DECIMAL(12,2) NOT NULL,\n  DUE_DATE DATE\n);\n",
    "deploy/crontab": "0 1 1 * * /opt/billing/run-job.sh monthlyBilling\n",
}

MAINFRAME = {"app/bms/SIGN00.bms": bms("SIGN00", "SIGN0A", "ENTER=Sign-on  F3=Exit"), "app/bms/MENU00.bms": bms("MENU00", "MENU0A", "ENTER=Go  F3=Exit"),
             "app/cpy/MENU02Y.cpy": MENU_TABLE, "app/cbl/SIGN00C.cbl": SIGNON, "app/cbl/MENU00C.cbl": MENU, "app/csd/DEMO.csd": CSD}

MIXED = {**{f"java/{k}": v for k, v in JAVA_WEB.items() if k.endswith(".java") and "Controller" not in k}, **{f"dotnet/{k}": v for k, v in DOTNET.items() if k.endswith(".cs")},
         **{f"php/{k}": v for k, v in PHP.items() if k.endswith(".php")}}
"""Java, C# and PHP, none with more than half the lines."""

FIXTURES = {"java": JAVA_WEB, "dotnet": DOTNET, "web-script": PHP, "batch": BATCH, "mainframe": MAINFRAME, "mixed": MIXED}


def write(root: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text)
    return root
