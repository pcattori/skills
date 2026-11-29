<!-- Replace examples with exact spec text. Omit empty sections and number
     across files. Use [-old-] and {+new+} for inline edits. Use diff fences for
     whole entries and before/after rows; don't add inline markers to those rows. -->

**`spec/glossary.md`**

1. **Quantity**

   ```diff
   +**Quantity**: A positive whole number of units of a wishlist item.
   ```

2. **Wishlist item**

   ```text
   **Wishlist item**: An entry on a person’s wishlist, with a required title, an optional description, [-and -]an optional link{+, and a requested quantity+}.
   ```

**`spec/behavior.md`**

3. **Visibility after removal**

   ```diff
   -- **Removing a claimed item hides it from the wishlist owner, but other shoppers can still see it.**
   +- **Removing a claimed item hides it from everyone except shoppers with an existing claim. They can keep, reduce, or release their claims, but no one can start or increase a claim.**
   ```

   **Why:** Removing an item should take unclaimed units off the table without canceling existing reservations.

4. **One claim per item**

   ```diff
   -- **Each item can have at most one claim.**
   ```
