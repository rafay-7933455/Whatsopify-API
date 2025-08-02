1\. Chrome extension framework

2\. Build a chrome extension

3\. Use API of shopify via shopilam

4\. Build a chatbot

6\. Build an AI model (I. To response to the inquiries relating delivery status, II. Price inquiry)

7\. Frontend

8\. UI/UX design





Price inquiry:

Customer can ask about price in different way (screenshot, name etc)

###  				**Unanswered Questions**



Which framework are we going to use? (Django/Flask/FAST)

Can we use OpenAI API instead of training a new model? If not, which LLM are we goin to use?

Are we making the APP for the reseller?

Which architecture are we going to use?

1. Frontend calls to the LLM and LLM calls shopilam API
2. Frontend calls the endpoint of our backend, backend uses LLM to parse data, call shopilam API, and returns response.
3. Frontend calls to the LLM and LLM calls our backend APIs. Backend calls the shopilam APIs, and return the data to the LLM.



###  			**APIs required form shopilam:**

##### **1. Authorization for Shopilam APIs (Test Login**)

 	**Reason:** We can create a new user when developing the functions but it will be hard to generate test data for all the schemas.



##### **2. Get all orders of the client.**

 	**Status:** Not available

 	**Endpoint:** N/A

 	**Reason:** Client might request the status of all the orders.

 	**Input from the extension side:** Client id and also any or none of the filters in the GET /api/v1/orders API.



##### **3. Get all the orders of the reseller.**

 	**Status:** Already available

 	**Endpoint:** GET /reseller/order

 	**Reason:** So the reseller can check all their orders.

 	**Input from the extension side:** Reseller id/token.

 	**Required output:** Shipper Info, Courier Info, Order Date, Order Details (to be discussed what to include in it)

 	**Current output:** String



##### **4. Get price of a single product.**

 	**Status:** Not available

 	**Endpoint:** N/A

 	**Reason:** To entertain the price query of the user.

 	**Input from the extension side:** Product name, Reseller ID.

 	**Required output:** Price

 	**Current output:** N/A



##### **5. Get delivery status of a particular order or many orders.**

 	**Status:** Not available

 	**Endpoint:** N/A

 	**Reason:** To entertain the delivery status query of the client.

 	**Input from the extension side:** Order number, Order date.

 	**Required output:** Shipper Info, Courier Info, Order Date, Order Details (to be discussed what to include in it)

 	**Current output:** N/A



##### **6. Get the complete catalogue of the reseller.**

 	**Status:** Not available

 	**Endpoint:** N/A

 	**Reason:** To entertain the price query of the customer.

 	**Input from the extension side:** N/A

 	**Required output:** Product Image, Product Name, Remaining Product Quantity, Product Description per product

 	**Current output:** N/A





### **API endpoints to be made:**

1. ##### **GET: items from the catalogue**

 	**Body:** reseller name/ id (token/key)

\*\*Headers:\*\* N/A







##### **2. GET: price of an item**

 	**Body:** reseller name/id (token/key), price name

 	**Headers:** N/A



##### **3. GET: details of a 1 particular order**

 	**Body:** reseller name/id (token/key), order id

 	**Header:** N/A



##### **4. GET: details of all orders of a single customer**

 	**Body:** reseller name/id (token/key), customer id

 	**Header:** N/A



##### **5. GET: details of all the orders of a reseller**

 	**Body:** reseller name/id (token/key)

 	**Header:** auth token of reseller



### **Example workflow:**

###### User Input (Text and/or Image)

######         ↓

###### FastAPI Backend Receives Input

######         ↓

###### Intent Classification:

######     ├── Price Inquiry

######     │     ├── Use FAISS (with OCR if image is provided)

######     │     └── Prompt Ollama with product context

######     └── Delivery Inquiry

######           ├── Extract Order ID (from text or OCR)

######           └── Query Order DB → Prompt Ollama with status

######         ↓

###### Return Response to User



1. User sends the query and/or image.
2. If image is detected, then OCR extracts text from the image.

 	2.1. User message and the text from the image is combined to form a query.

3\. Else only the text message is used to create the query.

4\. The intent of the message is detected.

5\. If the model is unable to detect the intent of the message, it aske the user to try again with clear words.

6\. If the intent is "order\_inquiry", then a query is formed to be sent to the ollama to extract specific details from the message such as order number if a particular order is to be tracked or customer number if more orders to be tracked.

7\. If the order intent is "price\_inquiry", then a query id formed to be sent to the olama to extract specific details in the message such as, product name, product number etc.

8\. API call is made according to the details extracted from the user message. to get data.

9\. The data is then fed to ollama, to make a structured message out of the received data.

10\. The message is sent to the user.



#####  			**Main Components to study/implement**



1. Fast API or any other suitable API platform.
2. Suitable AI model based on our target audience.
3. Suitable OCR for image to text conversion.
4. Chat caching for session.
5. Normal conversation handling.

BEANIE



##### **DB tables:**

1. Notes for customer.
2. Notes for individual message.
3. Filters
4. Messages of every customer.



Notes: Only show the in transit orders of the customer.



##### **API:**

1. GET: notes of a chat
2. POST: add notes to a customer
3. POST: add notes to a single message
4. PUT: add filter to chat
5. GET: notes of a single message
6. GET: all orders of a single customer using a button
7. GET: all orders of a single customer without using a button
8. GET: a single order of a customer using order tracking number
