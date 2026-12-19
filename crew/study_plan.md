## 📚 3‑Day Study Plan  

| Day | Topics & Activities | Time Estimate |
|-----|----------------------|---------------|
| **Day 1** | **HTTP Methods** – GET vs. POST  <br>**CSS Box Model** – margin, border, padding, content  <br>**Class vs. Generic Selectors** | 2 h |
| **Day 2** | **JavaScript Arrays** – `[]`, `new Array()`, `Array.of()`, `Array.from()`  <br>**PHP `implode` / `explode`** – syntax & examples | 2 h |
| **Day 3** | **MVC Architecture** – concept & Laravel diagram  <br>**HTML Forms** – inputs, nested lists, HTML5 features (autofocus, required, rating, textarea)  <br>**MIME Types** – meaning, importance, common types | 2.5 h |

---

### Day 1 – HTTP & CSS Basics  

1. **Read (15 min)**  
   *Article/section on HTTP methods – focus on when to use GET vs. POST.*  

2. **Watch (10 min)**  
   *Short video demo of a GET request (query string) vs. a POST request (form body).*  

3. **Hands‑on (30 min)**  
   - Create two simple HTML pages: one that sends a **GET** request (`?name=John`) and one that sends a **POST** request (form with `method="post"`).  
   - Use your browser’s dev tools → Network tab to see the difference.  

4. **Read (20 min)**  
   *CSS Box Model* – definitions of **margin**, **border**, **padding**, **content**.  

5. **Practice (30 min)**  
   - Build a small box (`div.box`) and give it distinct values for each box‑model part.  
   - Use the **Inspector** to see the highlighted areas.  

6. **Review (15 min)**  
   - Write a quick cheat‑sheet:  
     ```text
     GET  → URL query, safe, cacheable, length limits
     POST → body payload, not cached, can send large data
     ```  
   - List the four box‑model components and note the difference between **class selectors** (`.myClass`) and **generic (type) selectors** (`div`).  

---

### Day 2 – JavaScript Arrays & PHP String Functions  

1. **Read (15 min)**  
   *JavaScript array creation methods* – `[]`, `new Array()`, `Array.of()`, `Array.from()`.  

2. **Code Lab (35 min)**  
   - Open a console (browser or Node).  
   - Create the same array `[1,2,3]` using each method and log the result.  
   - Try converting a string `"a,b,c"` to an array with `Array.from()` and `Array.of()`.  

3. **Read (15 min)**  
   *PHP `implode` vs. `explode`* – purpose, syntax, return values.  

4. **Practice (30 min)**  
   ```php
   // explode example
   $csv = "red,green,blue";
   $colors = explode(",", $csv);   // ['red','green','blue']

   // implode example
   $list = implode(" | ", $colors); // "red | green | blue"
   ```  
   - Write a short script that takes an array of words, joins them with a dash, then splits them back.  

5. **Quiz Yourself (10 min)**  
   - What happens if you call `implode()` with an array that contains non‑string values?  
   - How does `Array.from()` differ from `Array.of()`?  

6. **Wrap‑up (5 min)**  
   - Add the key points to your cheat‑sheet.  

---

### Day 3 – MVC, Forms, and MIME  

1. **Read (20 min)**  
   *MVC pattern* – Model, View, Controller responsibilities.  

2. **Diagram (10 min)**  
   Sketch the Laravel MVC flow (see ASCII diagram below) and label each part.  

   ```
   +-------------------+        +-------------------+
   |   HTTP Request    |  -->   |   routes/web.php  |
   +-------------------+        +-------------------+
                                      |
                                      v
                               +--------------+
                               |   Controller |
                               +--------------+
                                      |
               +----------------------+-------------------+
               |                                          |
               v                                          v
        +------------+                              +------------+
        |   Model    |   <-- Eloquent ORM -->        |   View     |
        +------------+                              +------------+
               |                                          |
               +-------------------+----------------------+
                                   |
                                   v
                         +-------------------+
                         |   Blade Template  |
                         +-------------------+
   ```

3. **Hands‑on (30 min)**  
   - In a fresh Laravel project, generate a resource controller (`php artisan make:controller PostController --resource`).  
   - Look at the generated methods (`index`, `store`, etc.) and match them to MVC roles.  

4. **Read (15 min)**  
   *HTML Forms* – building a form with:  
   - Text input (`autofocus`)  
   - Required fields (`required`)  
   - Rating scale (`<input type="range">`)  
   - Comment box (`<textarea>`)  
   - Nested ordered/unordered lists inside the form for instructions.  

5. **Build (30 min)**  
   ```html
   <form action="/submit" method="post">
       <label>Name: <input type="text" name="name" autofocus required></label><br>

       <label>Rating:
           <input type="range" name="rating" min="1" max="5">
       </label><br>

       <label>Comments:<br>
           <textarea name="comments" rows="4" required></textarea>
       </label><br>

       <button type="submit">Send</button>

       <ol>
           <li>Fill out the fields.</li>
           <li>Check the rating.</li>
           <li>Write your comment.</li>
       </ol>
   </form>
   ```

6. **Read (10 min)**  
   *MIME Types* – what they are, why browsers need them, common types (`text/html`, `image/png`, `application/json`, `text/css`, `application/javascript`).  

7. **Quick Exercise (10 min)**  
   - Write a `.htaccess` (or server config) rule that forces the correct MIME type for `.json` files.  

8. **Final Review (10 min)**  
   - Add MVC, form elements, and MIME notes to your cheat‑sheet.  

---

## 📝 5‑Question Quiz (with Answers)

| # | Question | Answer |
|---|----------|--------|
| 1 | **When should you use a GET request instead of a POST request?** | Use GET for retrieving data without side effects (e.g., search queries). The data is placed in the URL query string, can be bookmarked, and is cache‑friendly. |
| 2 | **List the four components of the CSS box model in order from the outside to the inside.** | Margin → Border → Padding → Content |
| 3 | **What is the difference between `Array.from()` and `Array.of()` in JavaScript?** | `Array.from()` creates an array from an *iterable* or *array‑like* object (e.g., a string or NodeList). `Array.of()` creates an array from the *arguments* passed to it, preserving the values exactly (e.g., `Array.of(7)` → `[7]`). |
| 4 | **Given `$str = "apple|banana|cherry";`, write the PHP code to turn it into an array and then back into a string separated by commas.** | ```php $arr = explode("|", $str); // ['apple','banana','cherry'] $new = implode(", ", $arr); // "apple, banana, cherry" ``` |
| 5 | **Name two HTML5 input attributes that improve user experience and explain what they do.** | `autofocus` – automatically puts the cursor in the field when the page loads. `required` – prevents form submission until the field is filled, showing a built‑in validation message. |

Good luck with your studies! 🎓 Feel free to revisit any section of the plan or quiz whenever you need a quick refresher.