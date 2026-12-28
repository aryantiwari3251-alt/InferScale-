JavaScript can run:
- In a browser (Chrome, Firefox, etc.).
- In Node.js (to execute JavaScript outside the browser, including backend development).

Declaration of variables could be done in three ways:
var name = "Aryan"; // older way of declaration
let age = 20;       // variable whose value can get changed(used mostly nowadays)
const city = "Delhi"; // variable that cannot be reassigned

let name = "Aryan";          // String
let age = 20;                // Number
let isStudent = true;        // Boolean
let marks = null;            // Null
let result;                  // Undefined

let numbers = [10, 20, 30];  // Array

let user = {                 // Object
    name: "Aryan",
    age: 20
};

console.log(number[1]); // Arrays
console.log(user.name); // objects

# == vs ===
console.log(5 == "5");  // true
console.log(5 === "5"); // false

-> == compares values after possible type conversion.
-> === compares value and type.
Prefer === in your projects.

# loop:
for (let i = 0; i < 5; i++) {
    console.log(i);
}

# for....of:
const numbers = [10, 20, 30];

for (const num of numbers) {
    console.log(num);
}

# Arrow functions:
const add = (a, b) => {
    return a + b;
};

console.log(add(10, 20));

---------OR------------
const add = (a, b) => a + b;

# Array Methods:
const numbers = [1, 2, 3, 4, 5];

-> map() - Creates a new arrays by transforming elements basically change into another one

const doubled = numbers.map(num=>num*2);

console.log(doubled); // [2,4,6,8,10]

-> filter() - Selects elements based on condition

const even = numbers.filter(num=> num%2==0);
console.log(even); // [2,4]

-> find() - Finds the first matching element

const ans = numbers.find(num=>num>3);
console.log(ans); // 4

forEach() - Performs an operation on each element

numbers.forEach(num=>{
    console.log(num);
});

# Objects and Destructuring:

const user = {
    name: "Aryan",
    age: 20,
    email: "xyz@gmail.com"
};

console.log(user.name);

**But javascript also provides destructuring**:
const { name,age,email} = user;

console.log(name);
console.log(age);

# Spread Operator:
-> spread operator(...) expands an array or object

With Arrays:-------------------------
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];

const result = [...arr1, ...arr2];

console.log(result);
// [1, 2, 3, 4, 5, 6]

With objects: ------------------------
const user = {
    name: "Aryan",
    age: 20
};

const updatedUser = {
    ...user,
    age: 21
};

# JSON:
- JSON stands for JavaScript Object Notation.
it is a format used to exchange data between applications

Example:
{
    "name": "Aryan",
    "age": 20,
    "isStudent": true
}

JavaScript provides two important methods:

**JSON.stringify()**:
-converts a javaScript object into a JSON string:

const user = {
    name: "Aryan",
    age: 20
};

const data = JSON.stringify(user);

console.log(data);
// {"name":"Aryan","age":20}

**JSON.parse()**:
Converts a JSON string into a JavaScript object.

const jsonData = '{"name":"Aryan","age":20}';

const user = JSON.parse(jsonData);

console.log(user.name); // Aryan

# Asynchronous JavaScript:
Suppose we request information from a server.The server might take 2 seconds to respond.
->We don't need to stop our entire application working while waiting.

Js handles this using asynchronous programming.
Three concepts to learn:
- Callbacks
- Promises
- Async/Await

**Async/Await**:
async function getData() {

    const response = await fetch("https://jsonplaceholder.typicode.com/users");

    const data = await response.json();

    console.log(data);
}

getData();

What happens here?
1. async declares an asynchronous function.
2. fetch() sends an HTTP request.
3. await waits for the request to complete.
4. response.json() reads and parses the response body.
5. data contains the returned JavaScript data.


