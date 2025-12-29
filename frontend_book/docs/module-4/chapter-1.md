# Chapter 1: Voice-to-Action with OpenAI Whisper

## Introduction to Voice Commands in Robotics

Voice-to-action systems enable natural human-robot interaction by allowing users to control robots through spoken commands. This chapter will introduce you to using OpenAI Whisper for capturing and interpreting voice commands in the context of humanoid robotics.

## Understanding OpenAI Whisper for Robotics

OpenAI Whisper is a state-of-the-art automatic speech recognition (ASR) system that can convert spoken language into text. For robotics applications, Whisper provides:

- High accuracy across multiple languages and accents
- Robustness to background noise in real-world environments
- Real-time processing capabilities suitable for interactive systems

### Installing and Setting Up Whisper

To get started with Whisper in your robotics project:

```bash
pip install openai-whisper
```

### Basic Whisper Usage for Voice Commands

```python
import whisper

# Load the model (choose tiny, base, small, medium, or large)
model = whisper.load_model("small")

# Transcribe audio file
result = model.transcribe("voice_command.wav")
print(result["text"])
```

## Capturing and Interpreting Voice Commands

### Audio Input Processing

For real-time voice command processing, you'll need to capture audio from a microphone and feed it to Whisper. Here's a basic example:

```python
import pyaudio
import wave
import whisper
import numpy as np

class VoiceCommandProcessor:
    def __init__(self):
        self.model = whisper.load_model("small")
        self.sample_rate = 16000
        self.chunk_size = 1024

    def record_audio(self, duration=3):
        """Record audio from microphone for specified duration"""
        audio_format = pyaudio.paInt16
        channels = 1

        p = pyaudio.PyAudio()

        stream = p.open(
            format=audio_format,
            channels=channels,
            rate=self.sample_rate,
            input=True,
            frames_per_buffer=self.chunk_size
        )

        frames = []
        for _ in range(0, int(self.sample_rate / self.chunk_size * duration)):
            data = stream.read(self.chunk_size)
            frames.append(data)

        stream.stop_stream()
        stream.close()
        p.terminate()

        # Save to WAV file for Whisper processing
        wf = wave.open("temp_audio.wav", 'wb')
        wf.setnchannels(channels)
        wf.setsampwidth(p.get_sample_size(audio_format))
        wf.setframerate(self.sample_rate)
        wf.writeframes(b''.join(frames))
        wf.close()

        return "temp_audio.wav"

    def process_voice_command(self, audio_file):
        """Process voice command and return transcription"""
        result = self.model.transcribe(audio_file)
        return result["text"]

    def listen_and_process(self):
        """Listen for voice command and process it"""
        print("Listening for voice command...")
        audio_file = self.record_audio(duration=5)
        command_text = self.process_voice_command(audio_file)

        print(f"Heard: {command_text}")
        return command_text
```

### Voice Command Interpretation

Once you have the transcribed text, you need to interpret it to determine the appropriate robot action:

```python
class CommandInterpreter:
    def __init__(self):
        # Define command patterns and their corresponding actions
        self.command_patterns = {
            "move forward": "move_forward",
            "move backward": "move_backward",
            "turn left": "turn_left",
            "turn right": "turn_right",
            "pick up object": "pick_up_object",
            "put down object": "put_down_object",
            "stop": "stop_robot",
            "shutdown": "shutdown_robot"
        }

    def interpret_command(self, transcribed_text):
        """Interpret transcribed text and return appropriate action"""
        # Convert to lowercase for comparison
        text_lower = transcribed_text.lower().strip()

        # Find the best matching command
        for pattern, action in self.command_patterns.items():
            if pattern in text_lower:
                return action

        # If no exact match, try fuzzy matching
        return self.fuzzy_match_command(text_lower)

    def fuzzy_match_command(self, text):
        """Try to match command using fuzzy logic"""
        # This is a simplified version - in practice, you'd use more sophisticated NLP
        if "move" in text and "forward" in text:
            return "move_forward"
        elif "move" in text and ("backward" in text or "back" in text):
            return "move_backward"
        elif "turn" in text and ("left" in text):
            return "turn_left"
        elif "turn" in text and ("right" in text):
            return "turn_right"
        elif "pick" in text or "grab" in text:
            return "pick_up_object"
        elif "stop" in text:
            return "stop_robot"
        else:
            return "unknown_command"
```

## Translating Speech to Actionable Instructions

### ROS 2 Integration

To integrate voice commands with ROS 2 for robot control:

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String

class VoiceControlNode(Node):
    def __init__(self):
        super().__init__('voice_control_node')

        # Publisher for robot movement commands
        self.cmd_vel_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        # Subscriber for voice commands
        self.voice_sub = self.create_subscription(
            String,
            'voice_commands',
            self.voice_command_callback,
            10
        )

        # Initialize voice processor and interpreter
        self.voice_processor = VoiceCommandProcessor()
        self.interpreter = CommandInterpreter()

        self.get_logger().info('Voice Control Node initialized')

    def voice_command_callback(self, msg):
        """Handle incoming voice command"""
        command = msg.data
        action = self.interpreter.interpret_command(command)

        self.get_logger().info(f'Processing command: {command} -> Action: {action}')

        # Execute the appropriate action
        self.execute_action(action)

    def execute_action(self, action):
        """Execute the interpreted action"""
        twist = Twist()

        if action == "move_forward":
            twist.linear.x = 0.5  # Move forward at 0.5 m/s
        elif action == "move_backward":
            twist.linear.x = -0.5  # Move backward at 0.5 m/s
        elif action == "turn_left":
            twist.angular.z = 0.5  # Turn left at 0.5 rad/s
        elif action == "turn_right":
            twist.angular.z = -0.5  # Turn right at 0.5 rad/s
        elif action == "stop_robot":
            # Stop the robot (zero velocities)
            pass  # Twist already has zero values
        else:
            self.get_logger().warn(f'Unknown action: {action}')
            return

        # Publish the command
        self.cmd_vel_pub.publish(twist)
```

### Advanced Voice Processing

For more sophisticated voice processing, consider using additional NLP techniques:

```python
import openai
from transformers import pipeline

class AdvancedVoiceProcessor:
    def __init__(self):
        # Use OpenAI API for more advanced NLP
        # Note: This requires an API key and may incur costs
        self.chat_completion = None  # Placeholder for OpenAI integration

        # Or use local models with transformers
        self.nlp_pipeline = pipeline("text-classification",
                                     model="facebook/bart-large-mnli")

    def extract_intent_and_entities(self, text):
        """Extract intent and entities from voice command"""
        # Example: "Move the red ball to the table"
        # Intent: "move_object"
        # Entities: {"object": "red ball", "destination": "table"}

        # This is a simplified example - in practice, you'd use more sophisticated NLP
        intent = self.classify_intent(text)
        entities = self.extract_entities(text)

        return {"intent": intent, "entities": entities}

    def classify_intent(self, text):
        """Classify the intent of the voice command"""
        candidate_labels = ["navigation", "manipulation", "status", "shutdown"]
        result = self.nlp_pipeline(text, candidate_labels)
        return result['labels'][0]  # Return the most likely intent

    def extract_entities(self, text):
        """Extract named entities from the command"""
        # This would use NER (Named Entity Recognition) in a real implementation
        # For now, return a simple example
        entities = {}

        if "ball" in text:
            entities["object"] = "ball"
        if "table" in text:
            entities["location"] = "table"
        if "left" in text:
            entities["direction"] = "left"
        if "right" in text:
            entities["direction"] = "right"

        return entities
```

## Integration with ROS 2

### Creating a Complete Voice Control System

```python
def main(args=None):
    rclpy.init(args=args)

    # Create and configure the voice control node
    voice_control_node = VoiceControlNode()

    # In a real application, you'd also want to continuously listen
    # This is just a simplified example
    voice_processor = VoiceCommandProcessor()

    # Example: Continuously listen for commands
    def continuous_listening():
        while rclpy.ok():
            command = voice_processor.listen_and_process()
            if command:
                # Publish the command to the ROS system
                cmd_msg = String()
                cmd_msg.data = command
                voice_control_node.voice_sub.publish(cmd_msg)

    # Run the listening loop in a separate thread
    import threading
    listening_thread = threading.Thread(target=continuous_listening)
    listening_thread.daemon = True
    listening_thread.start()

    try:
        rclpy.spin(voice_control_node)
    except KeyboardInterrupt:
        pass
    finally:
        voice_control_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Best Practices for Voice-to-Action Systems

### Handling Noise and Accuracy

- Use noise reduction techniques before sending audio to Whisper
- Implement confidence thresholds to filter out low-confidence transcriptions
- Provide audio feedback to users to confirm command recognition

### Error Handling

- Always have a fallback plan for unrecognized commands
- Implement timeouts for voice command processing
- Provide clear error messages when commands fail

### Privacy Considerations

- Be mindful of privacy when processing voice data
- Consider local processing options when possible
- Implement proper data handling for any stored voice commands

## Summary

This chapter introduced you to implementing voice-to-action systems using OpenAI Whisper for humanoid robots. You learned how to capture voice commands, process them with Whisper, interpret the commands, and integrate with ROS 2 for robot control. These capabilities form the foundation of natural human-robot interaction, enabling users to control robots through spoken commands.

In the next chapter, we'll explore cognitive planning with Large Language Models to translate natural language into complex robot action sequences.