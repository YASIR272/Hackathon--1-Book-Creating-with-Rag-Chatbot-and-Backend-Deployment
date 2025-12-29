# Data Model: ROS 2 Fundamentals for Humanoid Robot Control

## Overview
Data model for Module 1: The Robotic Nervous System (ROS 2) documentation content.

## Content Entities

### Chapter
- **Name**: Unique identifier for the chapter
- **Title**: Display title for the chapter
- **Content**: Markdown content for the chapter
- **Prerequisites**: List of required knowledge before reading
- **LearningObjectives**: List of objectives the user should achieve
- **Examples**: List of code examples included in the chapter
- **RelatedTopics**: List of related topics for further reading

**Validation Rules**:
- Title must be 5-100 characters
- Content must follow Markdown format
- LearningObjectives must be specific and measurable

### CodeExample
- **Id**: Unique identifier for the example
- **Title**: Brief description of the example
- **Language**: Programming language (e.g., "python", "bash")
- **Code**: Source code content
- **Description**: Explanation of what the code does
- **ExpectedOutput**: What the user should expect to see
- **FilePath**: Where the example file is located

**Validation Rules**:
- Code must be syntactically valid for the specified language
- ExpectedOutput should match the actual behavior of the code
- FilePath must be valid and accessible

### Topic
- **Name**: Unique name for the topic
- **Description**: Brief explanation of the topic
- **RelatedChapters**: List of chapters that cover this topic
- **ExternalResources**: Links to official documentation or references

### UserProgress
- **UserId**: Identifier for the user
- **ChapterId**: Which chapter the user is working on
- **CompletionStatus**: Enum (not_started, in_progress, completed)
- **LastAccessed**: Timestamp of last access
- **Notes**: User's personal notes about the chapter

## Relationships
- Chapter contains multiple CodeExample entities
- Chapter may reference multiple Topic entities
- Topic may be covered in multiple Chapter entities
- UserProgress tracks progress for a user across Chapters