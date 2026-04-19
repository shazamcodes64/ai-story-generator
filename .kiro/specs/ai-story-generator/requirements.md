# Requirements Document

## Introduction

The AI Story Generator is a Python-based feature that generates short stories from user-provided topics. It uses Python string manipulation and the `random` module to assemble story fragments into coherent short narratives. An optional integration with the ChatGPT API enables real AI-powered story generation for richer output. The feature serves as both a practical coding exercise exploring Generative AI concepts and a functional story generation tool.

## Glossary

- **Story_Generator**: The core Python module responsible for accepting a topic and producing a generated short story.
- **Topic**: A short text string provided by the user that serves as the theme or subject for story generation (e.g., "Space Adventure").
- **Story**: A short narrative text output produced by the Story_Generator based on a given Topic.
- **Story_Template**: A predefined string pattern containing placeholders that the Story_Generator fills in using the Topic and random story elements.
- **Story_Element**: A word or phrase randomly selected from curated lists (characters, settings, events, objects) used to populate Story_Templates.
- **Element_Pool**: A categorized collection of Story_Elements organized by type (characters, settings, events, objects) from which the Story_Generator randomly selects.
- **ChatGPT_Adapter**: An optional module that interfaces with the OpenAI ChatGPT API to generate stories using real AI instead of template-based generation.
- **Generation_Mode**: The method used for story creation, either "template" (local random generation) or "ai" (ChatGPT API generation).

## Requirements

### Requirement 1: Accept a Story Topic from the User

**User Story:** As a user, I want to provide a topic for my story, so that the generated story is relevant to my interest.

#### Acceptance Criteria

1. WHEN a Topic is provided as a non-empty string, THE Story_Generator SHALL accept the Topic and use it as the basis for story generation.
2. WHEN an empty string or whitespace-only string is provided as a Topic, THE Story_Generator SHALL return a descriptive error message indicating that a valid Topic is required.
3. THE Story_Generator SHALL strip leading and trailing whitespace from the provided Topic before processing.

### Requirement 2: Generate Stories Using Templates and Randomization

**User Story:** As a user, I want the generator to create unique short stories each time, so that I get varied and interesting narratives from the same topic.

#### Acceptance Criteria

1. WHEN a valid Topic is provided and the Generation_Mode is "template", THE Story_Generator SHALL produce a Story by selecting random Story_Elements from the Element_Pool and combining them with the Topic into a Story_Template.
2. THE Story_Generator SHALL maintain an Element_Pool containing at least 5 entries in each category: characters, settings, events, and objects.
3. WHEN the Story_Generator produces a Story, THE Story SHALL contain at least 3 sentences and no more than 8 sentences.
4. WHEN the Story_Generator produces a Story, THE Story SHALL include the user-provided Topic within the narrative text.
5. WHEN the Story_Generator is invoked multiple times with the same Topic, THE Story_Generator SHALL produce different Stories with high probability by using random selection from the Element_Pool.

### Requirement 3: Support Multiple Story Templates

**User Story:** As a user, I want stories to follow different narrative structures, so that the output feels more creative and less repetitive.

#### Acceptance Criteria

1. THE Story_Generator SHALL support at least 3 distinct Story_Templates, each with a different narrative structure.
2. WHEN generating a Story, THE Story_Generator SHALL randomly select one Story_Template from the available templates.
3. THE Story_Generator SHALL ensure each Story_Template contains placeholders for the Topic, at least one character, one setting, and one event.

### Requirement 4: Optional AI-Powered Story Generation via ChatGPT API

**User Story:** As a user, I want the option to generate stories using real AI, so that I can get more creative and contextually rich narratives.

#### Acceptance Criteria

1. WHERE the ChatGPT API integration is enabled, THE ChatGPT_Adapter SHALL send the Topic to the OpenAI API and return the generated Story.
2. WHERE the ChatGPT API integration is enabled, THE ChatGPT_Adapter SHALL include a system prompt instructing the API to generate a short story of 3 to 6 sentences based on the provided Topic.
3. IF the ChatGPT API call fails due to a network error or invalid API key, THEN THE system SHALL log a descriptive warning and fall back to template-based generation.
4. IF the ChatGPT API returns an empty or invalid response, THEN THE system SHALL log a descriptive warning and fall back to template-based generation.
5. WHERE the ChatGPT API integration is enabled, THE ChatGPT_Adapter SHALL read the API key from an environment variable named `OPENAI_API_KEY`.
6. IF AI mode is requested and the `OPENAI_API_KEY` environment variable is not set, THEN THE system SHALL raise a descriptive error indicating the API key is required.
7. THE ChatGPT_Adapter SHALL enforce a timeout of 30 seconds on API requests; IF the timeout is exceeded, THEN THE system SHALL fall back to template-based generation with a descriptive warning message.

### Requirement 5: Display the Generated Story

**User Story:** As a user, I want to see the generated story printed clearly, so that I can read and enjoy the output.

#### Acceptance Criteria

1. WHEN a Story is successfully generated, THE Story_Generator SHALL print the Story to the console with a header displaying the Topic.
2. WHEN a Story is successfully generated, THE Story_Generator SHALL separate the header from the Story body with a blank line for readability.
3. IF an error occurs during story generation, THEN THE Story_Generator SHALL print the error message to the console.

### Requirement 6: Command-Line Interface for Story Generation

**User Story:** As a user, I want to run the story generator from the command line, so that I can easily generate stories without modifying code.

#### Acceptance Criteria

1. THE Story_Generator SHALL provide a command-line interface that accepts a Topic as a positional argument.
2. WHERE the `--mode` option is provided, THE Story_Generator SHALL use the specified Generation_Mode ("template" or "ai").
3. WHEN no `--mode` option is provided, THE Story_Generator SHALL default to "template" Generation_Mode.
4. IF an invalid Generation_Mode is provided, THEN THE Story_Generator SHALL display a descriptive error message listing the valid modes.

### Requirement 7: Generative AI Research Documentation

**User Story:** As a learner, I want a documentation section explaining what Generative AI is with real-world examples, so that I understand the concepts behind the story generator.

#### Acceptance Criteria

1. THE project SHALL include a `README.md` file containing a section titled "What is Generative AI?" that provides a brief explanation of Generative AI.
2. THE README SHALL list at least 3 examples of Generative AI systems (e.g., ChatGPT, DALL·E, AI image generators).
3. THE README SHALL include at least 5 real-world use cases where Generative AI is applied (e.g., content writing, code generation, art creation, music composition, game design).
4. THE README SHALL include a section explaining how the AI Story Generator relates to Generative AI concepts.
