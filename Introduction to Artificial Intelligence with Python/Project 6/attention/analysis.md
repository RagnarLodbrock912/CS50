# Analysis

## Layer 2, Head 7

This head appears to focus on **matching pronouns with their antecedents**.  
In many cases, personal pronouns like *he*, *she*, or *they* show strong attention weights toward the noun or proper name that they refer back to. This suggests the head may help the model keep track of coreference — understanding who or what is being talked about across the sentence.

Example Sentences:
- Maria went to the park because **she** wanted to relax.
- The engineers reviewed the blueprint, and **they** suggested changes.
- Alex called Dimitri after **he** finished the meeting.
- When the teacher arrived, **they** began the lesson.

## Layer 5, Head 3

This head often connects **nouns with their adjectives**.  
When a descriptive adjective appears before a noun, the attention from the noun token tends to be strongest toward the adjective, and sometimes vice versa. This could indicate that the head is encoding modifier–modified relationships, useful for understanding the properties of entities.

Example Sentences:
- The **red** balloon floated into the sky.
- He admired the **ancient** ruins.
- She bought a **small** notebook for sketches.
- The **delicious** cake was gone within minutes.

## Layer 6, Head 11

This head appears to associate **verbs with their direct objects**.  
When a verb has a clear direct object, the verb token often pays attention to that object token (and sometimes the object pays attention back). That suggests this head helps encode who/what is being acted upon — important for event semantics and relation extraction.

Example Sentences:
- The chef **chopped** the onions quickly.
- She **wrote** the report before lunch.
- They **built** a fence around the garden.
- He **solved** the problem in under an hour.

## Layer 8, Head 2

This head seems to attend to **prepositions and their noun phrases** (prepositional attachments).  
Preposition tokens frequently attend to the head noun of their prepositional phrase, and the head noun often attends back to the preposition. This may help the model decide attachment and interpret phrase roles (e.g., location, source, instrument).

Example Sentences:
- The book on **the table** belonged to Anna.
- She walked through **the park** at dusk.
- He put the keys in **his pocket**.
- The cat jumped onto **the windowsill**.

