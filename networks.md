## IP Address:
- An IPv4 address is a 32-bit address, generally represented using four octets.

EXAMPLE:
192.168.1.10
In binary: 11000000.10101000.00000001.00001010

-->each octet contains 8 bits,giving us 32 bit in total.

-> Suppose multiple computers are connected to same network just like computers connected to a college network--*Network Address*
-> A *subnet (subnetwork)* is a smaller, logically separated network within a larger network.

                 COLLEGE NETWORK
                       |
          +------------+------------+
          |                         |
      SUBNET 1                  SUBNET 2
   (Computer Lab)               (Library)
          |                         |
   Network Address:          Network Address:
    192.168.1.0                192.168.2.0
          |                         |
     +----+----+               +----+----+
     |    |    |               |    |    |
    PC1  PC2  PC3             PC4  PC5  PC6
     |    |    |               |    |    |
    .10  .11  .12             .10  .11  .12
-->Notice that both subnets can have a computer with Host ID .10, because their complete IP addresses are different.

*Think of it this way:*
- Network Address = Address identifying the entire computer lab network.
- Host Address = Address identifying an individual computer within that lab.

# Ports:
*IP Address* --> determines the location of that server
*Port number*--> determines which service or program on the server it wants to use( 16 bits)-- total 0-65535 ports
Service can be webpage,FTP,Email

127.0.0.1:8000

Here:
- 127.0.0.1 → IP address (localhost).
- 8000 → Port number.
![img](types_ports.png)

- common port is 80 which used by most of the people 
- port 80 is associated with *HTTP*,i.e. web pages
- port 443 is associated with *HTTPS* for secured communication
- 25 port is default port for *SMTP(simple mail transfer protocol)*,SMTP is used to send emails from one mail server to another,i.e. used for server-to-server SMTP communication.

