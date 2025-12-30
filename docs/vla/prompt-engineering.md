# Prompt Engineering for Robotics

Just as with text-based LLMs, the way you phrase instructions for a VLA model significantly impacts its success rate.

## Instruction Tuning

VLAs are typically fine-tuned on short, imperative commands. Avoid conversational filler.

| ❌ Poor Prompt | ✅ Effective Prompt |
|---------------|-------------------|
| "Hey robot, could you please maybe pick up that red thing over there?" | "Pick up the red cube." |
| "I want you to put the block in the box." | "Place the block in the container." |
| "Go to the kitchen and find me an apple." | "Navigate to the apple." |

## Spatial Grounding

Use relative spatial references to help the model disambiguate objects.
- **Good**: "Pick up the object **on the left**."
- **Good**: "Move the block **behind** the cup."

## Multi-Stage Tasks

Most current VLA models are "single-step" action predictors. For complex tasks, break them down into discrete sub-tasks.

**Task: Make coffee**
1. "Pick up the coffee pod."
2. "Insert the pod into the machine."
3. "Press the start button."

## Handling Uncertainty

If the model is unsure, it may exhibit "jittery" behavior.
- **Tip**: If the robot is confused by a prompt, try using more specific nouns (e.g., "red cylinder" instead of "red thing").
- **Tip**: Ensure the object is clearly visible in the center of the camera frame before sending the command.