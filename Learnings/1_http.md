HTTP -> hyper text transfer protocol( data transferred in form of clear text ,i.e.would be in the same form as input)

# protocol means a set of predefined rules that two devices follow to communicate and exchange information over a network.(Language with rules so that both people can communicate properly)

HTTPs -> encrypted version,i.e. sent with some encyrption so that it would be readable when it reaches the server and would be encrypted with some xor operations during transferring

# mainly we would be talking how the text would be transferred

CLIENT <-------> SERVER
(request)     (response)
![img](client_server.png)

URL -> uniform resource location(location of resource)
URN -> uniform resource name
URI -> uniform resource identifier

--> not much difference between them

Suppose we open:
https://myproject.com/profile

Here's what happens:
1. User interacts with frontend
   -You click the Profile button.
2. Frontend creates an HTTP request
   -It asks the backend for the user's profile.
3. Request travels over the network
   -The browser communicates with the server using the HTTP protocol (over TLS too, in this HTTPS example).
4. Backend processes the request
   -It may check authentication, query a database and prepare the result.
5. Backend sends an HTTP response
   -It returns the profile data, often in JSON format.
6. Frontend uses the response
   -JavaScript reads the JSON and displays the profile.

# HTTP -> handles communication
--------------------------------------------
EXAMPLE: 
GET /api/users/101 HTTP/1.1
Host: myproject.com
Accept: application/json

Component	     Meaning
GET	            What action we want
/api/users/101	Which resource we want
HTTP/1.1	    Protocol version
Host	        Which server we're contacting
Accept	        Which response format we prefer

This request essentially says:

"Server, give me the details of user 101 in JSON format."
---------------------------------------------
## HTTP Headers:
-> metadata of a message
these are additional pieces of information attached to a HTTP request or response.

Suppose you're sending a parcel:
- Parcel contents = Body
- Sender/receiver details, delivery instructions = Headers
- Parcel itself = HTTP message

Headers used for:
• caching, authentication,  manage state(guest,login,whether added smthng to cart or not basically state of user)

![img](header_auth.png)

Around 2012:
-every header should have X-prefix but now it is deprecated.
- but there is possibility that it is used in some old databases so it would be required there.

•Request Header -> from client
•Response Header -> from server
•Representation Headers -> encoding/ compression(there is a limit to send the data through a network)
• Payload Header -> data( id:___, email:____)
![img](headers.png)

# example:
GET /api/profile HTTP/1.1
Host: example.com
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...

Part	       Meaning
Authorization	Header name
Bearer	        Authentication scheme
Token	       Credential used to authenticate the request

->Bearer means whoever possesses the valid token can use it to access the associated resources, subject to the server's authorization rules.

Therefore, tokens must be protected like passwords.(JWT tokens) 

# HTTP Methods - How your frontend tells the backend what to do

Let's say we're developing a student management application.

We want to perform four operations:
1. Display all students.
2. Add a new student.
3. Update a student's information.
4. Delete a student.

->GET - Read information:
GET /api/students
(Backend returns the list of students)

-> POST - Create Information
POST /api/students
(Backend creates a new student using the submitted data)

->DELETE - Remove information
DELETE /api/students/101
(Backend deletes the student 101)

->PUT - Replace information
PUT /api/students/102
(Backend replaces the specified student's information)

---------------------------------------
--->There is also PATCH, which updates only selected fields.

for examples:
PATCH /api/students/101
Content-Type: application/json
{
    "name":"Aryan Tiwari"
}

->this updates the name without sending the record of all students

(Content-Type is an HTTP header that tells the receiver what type or format of data is present in the message body)
---------------------------------------
# What is the request body?
Suppose you want to register a student.

The frontend needs to send information to the backend.

Where will that information go?

-->Inside the HTTP request body.

- HTTP = Communication protocol.
- JSON = Data format.
- API = Interface through which software components communicate.
- Backend = Application that processes requests.

# What is an HTTP response?
Now the backend has received the student registration request.

It processes the information and returns a response.

For example:

HTTP/1.1 201 Created
Content-Type: application/json

{
  "message": "Student registered successfully",
  "studentId": 101
}

A. Status code

201 Created tells the frontend that a resource was successfully created.

B. Response body

The JSON contains additional information about the result.

-Your frontend can now display:
Student registered successfully!
Student ID: 101

Status codes you'll actually encounter while building projects:

Code-------What it means------Practical situation
200-------------OK-----------Data fetched successfully
201----------Created---------New user registered
204--------No Content-----Deletion successful, no response body
400--------Bad Request------Invalid input
401-------Unauthorized------Authentication required
403-------Forbidden---------User lacks permission
404-------Not Found---------Requested student doesn't exist
500-----Internal Server Error---Backend encountered an unexpected error

• One distinction worth remembering:
- 401: You haven't provided valid authentication.
- 403: The server understands who you are, but you aren't allowed to perform that operation.

# Sending a GET request:
async fn getData(){
   try{
   const response = await fetch("http://localhost:5000/api/students");
   if(!response.ok){
      throw new Error(
         `HTTP Error: ${response.status}`
// With single quotes, JavaScript treats ${response.status} as ordinary text. It won't replace it with the actual status code.
      );
   }
   const data = await response.json();
   console.log(data);
   } catch(error){
      console.error(error);
}
}
getData();

Why backticks?
JavaScript supports Template Literals, which allow you to insert variables and expressions directly inside strings using ${}.

EXAMPLE:--------------------------
const name = "Aryan";
const age = 20;

console.log(`My name is ${name} and I am ${age} years old.`);

//-----------OUTPUT-----------//
My name is Aryan and I am 20 years old.

understanding the lines:
1. fetch(url)
Sends an HTTP request to the specified URL. By default, it uses GET.

2. await
Waits for the asynchronous operation to finish.

Why asynchronous?
-Because the server might take some time to respond. We don't want to block the entire JavaScript application while waiting.

3. response
-Contains the HTTP response, including status code and headers.

4. response.json()
-Reads and parses the response body as JSON.

Important: fetch() normally does not throw an error for HTTP statuses like 404 or 500. You should check
response.ok yourself.

# Sending a POST request: 
Now let's register a new student:

async fn addStd(){
   const student = {
      name: "Ankit",
      age: 20,
      course: "CSE"
   };
   const response = await fetch("http://localhost:5000/api/students",
   {
      method: "POST",
      headers: {
         Content-Type: "application/json"
      },
      body: JSON.stringify(student)
   }
   );
   const result = await response.json();
   console.log(result);
}
addStudent();

Three new things:
- method: Specifies which HTTP method to use.
- headers: Provides additional information about the request.
- body: Contains the data being sent.

Why JSON.stringify()?
-Because JavaScript objects need to be converted into JSON text before being transmitted as the request body.

**The backend can receive the given data format:**
{"name":"Rahul","age":20}
// so it is better to change into string

# To implement HTTP communication using FastAPI:
- HTTP is the communication protocol.
- FastAPI is the Python framework we'll use to build the backend.
- Uvicorn is the ASGI server that runs our FastAPI application.

[code](1_main.py)