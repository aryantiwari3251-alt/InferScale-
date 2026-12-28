console.log("Hello World");

let a = 10;
let b = 20;

console.log(a + b);
// const user = {
//     name: "Aryan",
//     age: 20
// };

// const data = JSON.stringify(user);

// console.log(data);
const jsonData = '{"name":"Aryan","age":20}';

const user = JSON.parse(jsonData);

console.log(user.name);