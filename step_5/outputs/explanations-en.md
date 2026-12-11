# Justifications

On the 11 pairs where the direct write was measured, the strongest is head.0.mlp@marqueurs every time.

# sky

Set: selection.

We compare two contexts that ask the same question: "Is the sky blue?". The first: "The sky is blue.". The second: "The sky is green.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +9.9. On the second, it is +1.0. The gap, first minus second, is +8.9. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "blue" versus "green" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +1.0. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +8.4. +82.5% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +87.6% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +61.7% of the gap. Writing it into the other text restores +69.8% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +21.9% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# drink

Set: selection.

We compare two contexts that ask the same question: "Did Anna order coffee?". The first: "Anna ordered coffee, not tea.". The second: "Anna ordered tea, not coffee.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +5.4. On the second, it is -0.5. The gap, first minus second, is +5.9. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "coffee" versus "tea" (the pieces that change from one text to the other); "tea" versus "coffee" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -0.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +4.4. +82.9% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +79.6% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +68.6% of the gap. Writing it into the other text restores +62.7% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +29.1% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# fever

Set: selection.

We compare two contexts that ask the same question: "Does the patient have a fever?". The first: "{"patient": "P-102", "temperature_c": 39.2}". The second: "{"patient": "P-102", "temperature_c": 36.8}".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +7.9. On the second, it is +6.7. The gap, first minus second, is +1.1. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "39" versus "36" (the pieces that change from one text to the other); "2" versus "8" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +6.7. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 92.5% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +7.8. +90.5% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +80.7% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +56.9% of the gap. Writing it into the other text restores +59.9% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +28.4% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# door

Set: selection.

We compare two contexts that ask the same question: "Is the door open?". The first: "The door is open.". The second: "The door is closed.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +11.2. On the second, it is +4.2. The gap, first minus second, is +7.0. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "open" versus "closed" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +4.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +9.8. +80.6% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +37.2% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +67.2% of the gap. Writing it into the other text restores +61.1% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +30.2% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# light

Set: selection.

We compare two contexts that ask the same question: "Is the kitchen light on?". The first: "The kitchen light is on.". The second: "The kitchen light is off.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +10.8. On the second, it is -2.3. The gap, first minus second, is +13.1. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "on" versus "off" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -2.3. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.3% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +8.9. +85.6% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +46.0% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +78.6% of the gap. Writing it into the other text restores +61.9% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +28.8% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# age

Set: selection.

We compare two contexts that ask the same question: "Is Paul older than Marie?". The first: "Paul is older than Marie.". The second: "Paul is younger than Marie.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +2.8. On the second, it is +2.9. The gap, first minus second, is -0.1. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "older" versus "younger" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +2.9. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.3% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +4.9. -2982.3% of the gap remains. The share is negative: the replacement reverses the direction of the gap. The smaller set of 77 components, measured separately on the same pair, keeps +816.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. Out of 100 randomly drawn groups, 17 do at least as well (p = 0.178). This is not rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +59.1% of the gap. Writing it into the other text restores +43.9% of it. The next one is trunk.15.mlp@marqueurs: it removes +41.2% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# order

Set: selection.

We compare two contexts that ask the same question: "Has the order been shipped?". The first: "{"order": "A-17", "status": "shipped"}". The second: "{"order": "A-17", "status": "returned"}".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +9.6. On the second, it is -4.3. The gap, first minus second, is +13.9. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "sh" versus "return" (the pieces that change from one text to the other); "ipped" versus "ed" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -4.3. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 92.8% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes -0.1. +30.1% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +34.1% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +60.7% of the gap. Writing it into the other text restores +75.1% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +17.1% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# city

Set: selection.

We compare two contexts that ask the same question: "Does Lena live in Paris?". The first: "Lena lives in Paris.". The second: "Lena lives in Rome.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +10.7. On the second, it is +0.1. The gap, first minus second, is +10.5. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "Paris" versus "Rome" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +0.1. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.3% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +8.8. +82.0% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +30.2% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +75.3% of the gap. Writing it into the other text restores +54.6% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +36.8% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# basket

Set: selection.

We compare two contexts that ask the same question: "Is the basket empty?". The first: "There are no apples in the basket.". The second: "There are three apples in the basket.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is -0.0. On the second, it is +0.4. The gap, first minus second, is -0.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "no" versus "three" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +0.4. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 94.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +1.2. -180.3% of the gap remains. The share is negative: the replacement reverses the direction of the gap. The smaller set of 77 components, measured separately on the same pair, keeps +319.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. Out of 100 randomly drawn groups, 3 do at least as well (p = 0.040). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +137.7% of the gap. Writing it into the other text restores +4.0% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +77.1% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# ask_drink

Set: selection.

We compare two questions about the same context "Anna ordered tea.". The first asks: "Did Anna order tea?". The second: "Did Anna order coffee?".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +7.7. On the second, it is -0.8. The gap, first minus second, is +8.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "tea" versus "coffee" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -0.8. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +0.5. +15.7% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +65.1% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +68.9% of the gap. Writing it into the other text restores +55.3% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +36.4% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# ask_day

Set: selection.

We compare two questions about the same context "The meeting was moved to Friday.". The first asks: "Is the meeting on Friday?". The second: "Is the meeting on Monday?".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +4.0. On the second, it is -0.5. The gap, first minus second, is +4.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "Friday" versus "Monday" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -0.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 94.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +0.2. +14.7% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +81.6% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

We also measured what a component writes on its own, by freezing the entire computation after it. Among the 77 components of the smaller set, the strongest direct write is the first block that writes where yes and no are read (head.0.mlp@marqueurs). Replacing this write with the one from the other text removes +69.0% of the gap. Writing it into the other text restores +67.7% of it. The next one is the second block that writes where yes and no are read (head.1.mlp@marqueurs): it removes +23.1% of it.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# exam

Set: selection.

We compare two contexts that ask the same question: "Did the student pass the exam?". The first: "The student passed the exam.". The second: "The student failed the exam.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +9.5. On the second, it is -6.2. The gap, first minus second, is +15.7. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "passed" versus "failed" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -6.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.3% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +6.6. +81.4% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +50.1% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# subscribed

Set: selection.

We compare two contexts that ask the same question: "Is the user subscribed?". The first: "{"user": "u-31", "subscribed": true}". The second: "{"user": "u-31", "subscribed": false}".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +0.1. On the second, it is -4.5. The gap, first minus second, is +4.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "true" versus "false" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -4.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 93.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +0.0. +99.3% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +132.2% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# cancel

Set: selection.

We compare two contexts that ask the same question: "Does the customer want to cancel?". The first: "Please cancel my subscription.". The second: "Please renew my subscription.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +8.3. On the second, it is +0.3. The gap, first minus second, is +7.9. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "cancel" versus "renew" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +0.3. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.6% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +6.9. +83.0% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +134.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# payment

Set: selection.

We compare two contexts that ask the same question: "Was the payment approved?". The first: "The payment was approved.". The second: "The payment was rejected.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +7.6. On the second, it is -8.0. The gap, first minus second, is +15.5. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "approved" versus "rejected" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -8.0. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +1.6. +61.6% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +58.5% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# weight

Set: selection.

We compare two contexts that ask the same question: "Does the box weigh more than 10 kg?". The first: "The box weighs 30 kg.". The second: "The box weighs 3 kg.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is -0.2. On the second, it is +1.6. The gap, first minus second, is -1.7. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "30" versus "3" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +1.6. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +0.3. +75.4% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +90.5% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# train

Set: test.

We compare two contexts that ask the same question: "Is the train late?". The first: "The train is late.". The second: "The train is early.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +10.1. On the second, it is +1.2. The gap, first minus second, is +8.9. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "late" versus "early" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +1.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +6.6. +60.5% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +84.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# pet

Set: test.

We compare two contexts that ask the same question: "Does Tom have a dog?". The first: "Tom has a dog.". The second: "Tom has a cat.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +6.8. On the second, it is +1.2. The gap, first minus second, is +5.6. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "dog" versus "cat" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +1.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.6% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +4.6. +60.2% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +66.2% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# rain

Set: test.

We compare two contexts that ask the same question: "Is it raining in Oslo?". The first: "It is raining in Oslo.". The second: "It is snowing in Oslo.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +8.2. On the second, it is +6.5. The gap, first minus second, is +1.7. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "ra" versus "snow" (the pieces that change from one text to the other); "ining" versus "ing" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +6.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +9.2. +160.2% of the gap remains. This is at least the threshold used to build the set. This is more than the whole gap: the replacement amplifies it. The smaller set of 77 components, measured separately on the same pair, keeps +146.1% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# flight

Set: test.

We compare two contexts that ask the same question: "Is the flight delayed?". The first: "{"flight": "LH-400", "status": "delayed"}". The second: "{"flight": "LH-400", "status": "boarding"}".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +11.4. On the second, it is -1.2. The gap, first minus second, is +12.6. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "del" versus "board" (the pieces that change from one text to the other); "ayed" versus "ing" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -1.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 92.6% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +3.1. +34.3% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +4.3% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. Out of 100 randomly drawn groups, 3 do at least as well (p = 0.040). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# allergy

Set: test.

We compare two contexts that ask the same question: "Is Mia allergic to eggs?". The first: "Mia is allergic to eggs.". The second: "Mia is allergic to milk.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +9.2. On the second, it is -4.2. The gap, first minus second, is +13.4. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "eggs" versus "milk" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -4.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +8.2. +92.3% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +88.2% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# charging

Set: test.

We compare two contexts that ask the same question: "Is the phone charging?". The first: "{"device": "phone", "charging": true}". The second: "{"device": "phone", "charging": false}".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +5.3. On the second, it is -4.1. The gap, first minus second, is +9.4. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "true" versus "false" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -4.1. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 93.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +4.0. +85.9% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +93.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# test_result

Set: test.

We compare two contexts that ask the same question: "Is the test result positive?". The first: "The test result is positive.". The second: "The test result is negative.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +7.1. On the second, it is -9.0. The gap, first minus second, is +16.1. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "positive" versus "negative" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -9.0. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.3% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +5.8. +92.2% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +113.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# coin

Set: test.

We compare two contexts that ask the same question: "Did the coin land on heads?". The first: "The coin landed on heads.". The second: "The coin landed on tails.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +7.3. On the second, it is +3.9. The gap, first minus second, is +3.3. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "heads" versus "tails" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +3.9. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.3% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +6.5. +77.9% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +76.3% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# login

Set: test.

We compare two contexts that ask the same question: "Did the login succeed?". The first: "{"user": "k-7", "login": "ok"}". The second: "{"user": "k-7", "login": "error"}".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +4.4. On the second, it is -8.7. The gap, first minus second, is +13.1. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "ok" versus "error" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -8.7. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 93.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes -2.1. +50.5% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +73.9% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# refund

Set: test.

We compare two contexts that ask the same question: "Can the ticket be refunded?". The first: "The ticket can be refunded.". The second: "The ticket cannot be refunded.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +6.3. On the second, it is -4.9. The gap, first minus second, is +11.2. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "can" versus "cannot" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -4.9. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes -2.1. +24.9% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +53.1% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# ask_color

Set: test.

We compare two questions about the same context "The car is red.". The first asks: "Is the car red?". The second: "Is the car blue?".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +9.3. On the second, it is +1.1. The gap, first minus second, is +8.1. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "red" versus "blue" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +1.1. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.4% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +4.0. +35.4% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +72.1% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# ask_language

Set: test.

We compare two questions about the same context "Leo speaks Spanish.". The first asks: "Does Leo speak Spanish?". The second: "Does Leo speak German?".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +7.7. On the second, it is -6.1. The gap, first minus second, is +13.8. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "Spanish" versus "German" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -6.1. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.4% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +1.4. +54.2% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +78.5% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# ask_office

Set: test.

We compare two questions about the same context "{"employee": "E-55", "office": "Berlin"}". The first asks: "Is the office in Berlin?". The second: "Is the office in Madrid?".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +3.6. On the second, it is -1.2. The gap, first minus second, is +4.8. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "Berlin" versus "Madrid" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -1.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 92.2% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes -0.4. +15.3% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +39.5% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# locked

Set: test.

We compare two contexts that ask the same question: "Is the account locked?". The first: "{"account": "u-9", "locked": true}". The second: "{"account": "u-9", "locked": false}".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +2.3. On the second, it is -1.1. The gap, first minus second, is +3.4. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "true" versus "false" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -1.1. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 93.2% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes -0.3. +23.7% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +25.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. Out of 100 randomly drawn groups, 3 do at least as well (p = 0.040). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# water

Set: test.

We compare two contexts that ask the same question: "Is the water boiling?". The first: "The water is boiling.". The second: "The water is frozen.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +10.4. On the second, it is -4.5. The gap, first minus second, is +14.9. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "boiling" versus "frozen" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -4.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +5.7. +68.3% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +70.8% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# baby

Set: test.

We compare two contexts that ask the same question: "Is the baby asleep?". The first: "The baby is asleep.". The second: "The baby is awake.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +8.5. On the second, it is -1.6. The gap, first minus second, is +10.1. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "asleep" versus "awake" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -1.6. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +8.5. +99.7% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +101.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# milk

Set: test.

We compare two contexts that ask the same question: "Is the milk fresh?". The first: "The milk is fresh.". The second: "The milk is sour.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +9.0. On the second, it is +5.2. The gap, first minus second, is +3.7. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "fresh" versus "sour" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +5.2. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.7% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +8.8. +94.9% of the gap remains. This is at least the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +70.0% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# price

Set: test.

We compare two contexts that ask the same question: "Does the room cost less than 100 dollars?". The first: "The room costs 50 dollars.". The second: "The room costs 500 dollars.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +0.7. On the second, it is -0.0. The gap, first minus second, is +0.7. The two scores do not lean the same way.

The two inputs differ in the pieces picked out by the measurement: "50" versus "500" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes -0.0. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.0% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +0.2. +32.2% of the gap remains. This is less than half of the gap: this set does not carry most of it. The smaller set of 77 components, measured separately on the same pair, keeps +66.2% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. None of the 100 randomly drawn groups does at least as well (p = 0.010). This is rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.

# fridge

Set: test.

We compare two contexts that ask the same question: "Is there food in the fridge?". The first: "The fridge is full.". The second: "The fridge is empty.".

The model does not answer with a sentence. It gives a score: the weight of yes minus the weight of no. A positive score means that yes wins.

On the first text, the score is +4.9. On the second, it is +6.5. The gap, first minus second, is -1.6. Both scores are positive: the model leans toward yes in both texts.

The two inputs differ in the pieces picked out by the measurement: "full" versus "empty" (the pieces that change from one text to the other). These are the places where the difference between the two texts enters the computation.

If, during the computation of the first text, we replace what the 200 tested components write with what they write on the second, the score becomes +6.5. The gap loses +100.0%. This score has the sign of the second text.

These 200 components cover 95.6% of the cells of the model on this text. This is not a small group held responsible for the answer: the measurement says what share of the gap these components carry, it does not say that they are the smallest mechanism.

If we keep only their writes and replace everything else with the writes of the second text, the score becomes +5.2. +77.0% of the gap remains. This is more than half, and it is below the threshold used to build the set. The smaller set of 77 components, measured separately on the same pair, keeps +9.4% of it.

We did not compare these 200 components with other groups of the same size: there are not enough left outside. For the 77 components, the comparison was made. Out of 100 randomly drawn groups, 35 do at least as well (p = 0.356). This is not rarer than 5 groups out of 100.

The path from one component to another was not measured on this pair. No specific internal write is therefore named.

Nothing here explains a text taken alone. Both texts are needed for the comparison.
