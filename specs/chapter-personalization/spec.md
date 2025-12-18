# Feature Specification: Chapter-Level Personalization

**Feature Branch**: `004-chapter-personalization`
**Created**: 2025-12-17
**Status**: Draft
**Points**: +50 (Bonus Feature)
**Input**: "Enable logged-in users to personalize individual chapters (depth, example focus, assumptions) with persistent preferences that override global profile settings"

**Constitutional Compliance**: Adheres to Agent Behavior Rule 4 (respect user preferences) and enhances Retrieval-Augmented Learning (Pillar III) by allowing fine-grained control over content adaptation.

---

## Executive Summary

This feature extends the Authentication & User Profiling system by enabling chapter-level customization. Users can adjust learning depth, example focus, and assumed knowledge for specific chapters while maintaining global profile defaults for others.

**Key Components**:

1. **Chapter Personalization UI**: "Personalize Chapter" button and modal on every chapter page
2. **Three Customization Dimensions**:
   - **Depth**: Overview / Balanced / Deep (controls technical detail level)
   - **Example Focus**: Software / Balanced / Hardware (prioritizes example types)
   - **Assumptions**: Beginner-Friendly / Balanced / Assumes Prior Knowledge (controls prerequisite explanations)
3. **Preference Persistence**: Store chapter-specific settings per user in database
4. **Preference Application**: Override global profile settings when answering chapter-specific questions
5. **Visual Indicators**: Show which chapters have custom personalization applied

**Value Proposition**: Enables learners to tailor content to their current learning goals and context (e.g., focus deeply on one topic while getting high-level overview of another).

**Dependencies**:
- Authentication & User Profiling feature (must be logged in)
- Neon Serverless Postgres (store chapter preferences)
- PersonalizationAgent (apply chapter-specific parameters)
- Base chatbot system (receive overridden parameters)

---

## User Scenarios & Testing

### User Story 1 - Customize Chapter Depth (Priority: P1)

A learner is very interested in "ROS 2 Launch Files" and wants deep technical details, but prefers high-level overviews for other ROS 2 chapters.

**Why this priority**: Core feature value - allows focused deep dives without overwhelming the entire course experience.

**Independent Test**: Log in, navigate to "ROS 2 Launch Files" chapter, click "Personalize Chapter", set Depth to "Deep", save. Ask chatbot "Explain launch file syntax". Verify response includes XML schema details, advanced features, edge cases. Navigate to different ROS 2 chapter, verify it uses global profile settings (not deep).

**Acceptance Scenarios**:

1. **Given** a logged-in user is reading any chapter, **When** they look for the "Personalize Chapter" button, **Then** they see it in a consistent location (top-right of chapter content)
2. **Given** a user clicks "Personalize Chapter", **When** the modal opens, **Then** they see three sliders/selectors: Depth (Overview/Balanced/Deep), Example Focus (Software/Balanced/Hardware), Assumptions (Beginner-Friendly/Balanced/Assumes Prior Knowledge)
3. **Given** a user adjusts Depth to "Deep", **When** they click "Save", **Then** the preference is persisted and the modal closes with confirmation "Chapter personalization saved"
4. **Given** a user has personalized a chapter with Depth="Deep", **When** they ask the chatbot a question about that chapter, **Then** the response includes detailed technical explanations, advanced features, and edge cases
5. **Given** a user has personalized one chapter, **When** they navigate to a different unpersonalized chapter and ask the chatbot a question, **Then** the response uses their global profile settings (not the personalized chapter's settings)
6. **Given** a user returns to a previously personalized chapter in a later session, **When** they click "Personalize Chapter", **Then** the modal shows their saved settings pre-selected

---

### User Story 2 - Adjust Example Focus (Priority: P1)

A learner has a Jetson Orin but wants to focus on software-only examples for the "Gazebo Simulation" chapter since they're not deploying to hardware yet.

**Why this priority**: Demonstrates independence of chapter settings from global profile. Even though user has hardware, they can choose software-focused examples for specific chapters.

**Independent Test**: User with global profile "Hardware: Jetson Orin" personalizes "Gazebo Simulation" chapter with Example Focus="Software". Ask about simulation setup. Verify response prioritizes software/cloud workflows, not Jetson deployment.

**Acceptance Scenarios**:

1. **Given** a user with global profile "Hardware: Jetson Orin" personalizes a chapter with Example Focus="Software", **When** they ask about deployment in that chapter, **Then** the chatbot prioritizes software-based examples (simulation, cloud) over Jetson-specific examples
2. **Given** a user with global profile "Hardware: None" personalizes a chapter with Example Focus="Hardware", **When** they ask about deployment in that chapter, **Then** the chatbot includes hardware examples and notes "You indicated no hardware in your profile, but here's how it would work with hardware..."
3. **Given** a user sets Example Focus="Balanced", **When** they ask a deployment question, **Then** the chatbot provides both software and hardware examples, giving equal weight to each
4. **Given** a user asks a question not related to examples (e.g., conceptual question), **When** the chatbot responds, **Then** the Example Focus setting has minimal impact (focuses on depth and assumptions instead)

---

### User Story 3 - Modify Assumptions (Priority: P1)

A learner with global profile "Software: Beginner" is already familiar with ROS 1 and wants the "ROS 2 Migration" chapter to assume ROS 1 knowledge without beginner explanations.

**Why this priority**: Allows users to skip prerequisites they already know for specific chapters, saving time and maintaining engagement.

**Independent Test**: User with global profile "Software: Beginner" personalizes "ROS 2 Migration" chapter with Assumptions="Assumes Prior Knowledge". Ask "What are the differences between ROS 1 and ROS 2?" Verify response assumes ROS 1 familiarity and jumps directly to differences, not ROS 1 basics.

**Acceptance Scenarios**:

1. **Given** a user with global profile "Software: Beginner" personalizes a chapter with Assumptions="Assumes Prior Knowledge", **When** they ask a question in that chapter, **Then** the chatbot skips basic programming and prerequisite explanations
2. **Given** a user with global profile "Software: Advanced" personalizes a chapter with Assumptions="Beginner-Friendly", **When** they ask a question in that chapter, **Then** the chatbot includes explanations of programming concepts and prerequisites (even though user is advanced globally)
3. **Given** a user sets Assumptions="Balanced", **When** they ask a question, **Then** the chatbot provides moderate explanations (brief prerequisite reminders but not exhaustive)
4. **Given** a user personalizes a chapter with Assumptions="Assumes Prior Knowledge", **When** they encounter an error in code, **Then** the chatbot still provides debugging help (assumptions apply to concepts, not troubleshooting)

---

### User Story 4 - Reset Chapter Personalization (Priority: P2)

A learner personalized several chapters but wants to reset one chapter back to their global profile settings.

**Why this priority**: Provides flexibility and corrects mistakes. Lower priority than setting preferences but important for user control.

**Independent Test**: Personalize a chapter with custom settings, click "Reset to Default" in the personalization modal, confirm reset, verify chatbot responses revert to global profile settings.

**Acceptance Scenarios**:

1. **Given** a user has personalized a chapter, **When** they click "Personalize Chapter" again and click "Reset to Default", **Then** they see a confirmation dialog "Reset this chapter to your global profile settings?"
2. **Given** a user confirms the reset, **When** the action completes, **Then** the chapter's personalization is removed from the database and the modal shows global defaults selected
3. **Given** a user resets a chapter's personalization, **When** they ask the chatbot a question about that chapter, **Then** the response uses their global profile settings (as if the chapter was never personalized)
4. **Given** a user resets all personalized chapters, **When** they view their chapter list, **Then** no visual indicators of personalization remain

---

### User Story 5 - View Personalized Chapters List (Priority: P3)

A learner wants to see which chapters they've personalized and what settings they chose.

**Why this priority**: Useful for managing personalization across many chapters. Lower priority as it's a convenience feature, not core functionality.

**Independent Test**: Personalize 3 chapters with different settings, navigate to "My Personalized Chapters" page, verify all 3 chapters are listed with their specific settings (Depth/Focus/Assumptions).

**Acceptance Scenarios**:

1. **Given** a user has personalized multiple chapters, **When** they navigate to "My Personalized Chapters" page (from profile menu), **Then** they see a list of all personalized chapters with their settings
2. **Given** a user views their personalized chapters list, **When** they click on a chapter name, **Then** they are navigated to that chapter
3. **Given** a user views a personalized chapter's settings in the list, **When** they want to modify them, **Then** they can click "Edit" to open the personalization modal without navigating to the chapter page
4. **Given** a user has no personalized chapters, **When** they navigate to "My Personalized Chapters" page, **Then** they see "You haven't personalized any chapters yet. Click 'Personalize Chapter' on any chapter to customize your learning experience."

---

### User Story 6 - Export/Import Personalization Settings (Priority: P4)

A learner wants to export their personalization settings to reuse on another device or share with a study group.

**Why this priority**: Nice-to-have for advanced users. Lowest priority as most users will set preferences once and use them across devices via account sync.

**Independent Test**: Personalize 3 chapters, click "Export Personalization Settings" in profile menu, download JSON file, verify it contains all chapter slugs and settings. Import on a different account/device, verify settings apply correctly.

**Acceptance Scenarios**:

1. **Given** a user clicks "Export Personalization Settings" in their profile menu, **When** the export completes, **Then** they download a JSON file containing all chapter slugs and their personalization settings
2. **Given** a user has an exported personalization file, **When** they click "Import Personalization Settings" and upload the file, **Then** the system validates the file format and applies all settings to their account
3. **Given** imported settings conflict with existing personalizations, **When** the import is applied, **Then** the user is prompted "Overwrite existing personalizations or merge (keep highest customization level)?"
4. **Given** a user imports settings for chapters they haven't unlocked/accessed yet, **When** they eventually access those chapters, **Then** the imported personalization is applied

---

### Edge Cases

#### Personalization Logic Edge Cases
- **What happens when a user sets contradictory preferences (Depth="Overview" but Assumptions="Assumes Prior Knowledge")?** Valid combination (quick refresher for someone who knows basics). Chatbot provides concise, high-level explanations without prerequisite details.
- **What happens when chatbot response for highly personalized settings (Depth="Deep" + Focus="Hardware" + Assumptions="Advanced") has no matching content?** Chatbot acknowledges "With your current settings, there's limited content. Would you like to adjust settings or see general information?"
- **What happens when two users with identical chapter personalizations ask the same question?** Responses should be deterministic (same personalization + same question = same response, modulo timestamp/context differences).

#### UI/UX Edge Cases
- **What happens when a user opens the personalization modal on mobile?** Modal is responsive, uses vertical sliders/radio buttons optimized for touch, full-screen on small devices.
- **What happens when a user navigates away from the personalization modal without saving?** Changes are discarded, existing personalization remains unchanged, no warning needed (non-destructive action).
- **What happens when visual indicator for personalized chapter is too subtle?** Use distinct icon (e.g., gear with colored badge) and optional "Personalized" label, configurable in accessibility settings.

#### Data Edge Cases
- **What happens when a chapter is renamed or slug changes?** Migration script updates chapter_slug in ChapterPreferences table. If chapter is deleted, personalizations are soft-deleted (marked inactive but retained for 90 days).
- **What happens when database query to retrieve chapter preferences fails?** Gracefully fall back to global profile settings, log error for monitoring, display transient message "Using default settings (personalization temporarily unavailable)."
- **What happens when a user has >100 personalized chapters?** Pagination on "My Personalized Chapters" page (25 per page), no performance degradation (indexed query).

#### Multi-Device Edge Cases
- **What happens when a user personalizes a chapter on Device A, then views it on Device B before preferences sync?** Preferences stored in database (not local storage), so they sync immediately. Edge case: if database is temporarily unavailable on Device B, fall back to global profile.
- **What happens when a user personalizes the same chapter simultaneously on two devices?** Last write wins (based on updated_at timestamp). Race conditions are unlikely (<1s granularity) but acceptable (user preferences, not critical data).

---

## Requirements

### Functional Requirements

#### UI Components (FR-UI-xxx)

- **FR-UI-001**: System MUST display "Personalize Chapter" button on every chapter page for logged-in users, positioned consistently (top-right of content)
- **FR-UI-002**: "Personalize Chapter" button MUST be hidden for non-logged-in users
- **FR-UI-003**: Clicking "Personalize Chapter" MUST open a modal with three customization controls: Depth, Example Focus, Assumptions
- **FR-UI-004**: Depth control MUST offer three options: Overview, Balanced, Deep (radio buttons or slider)
- **FR-UI-005**: Example Focus control MUST offer three options: Software, Balanced, Hardware (radio buttons or slider)
- **FR-UI-006**: Assumptions control MUST offer three options: Beginner-Friendly, Balanced, Assumes Prior Knowledge (radio buttons or slider)
- **FR-UI-007**: Personalization modal MUST show current settings pre-selected (defaults to global profile settings if chapter not yet personalized)
- **FR-UI-008**: Personalization modal MUST include "Save" button to persist changes
- **FR-UI-009**: Personalization modal MUST include "Reset to Default" button to remove chapter-specific personalization
- **FR-UI-010**: Personalization modal MUST include "Cancel" button to close without saving
- **FR-UI-011**: System MUST display visual indicator (e.g., gear icon with badge) on chapters that have custom personalization applied
- **FR-UI-012**: System MUST be responsive (modal works on desktop, tablet, mobile)

#### Preference Persistence (FR-PP-xxx)

- **FR-PP-001**: System MUST store chapter preferences in ChapterPreferences table with fields: preference_id, user_id, chapter_slug, depth_level, example_focus, assumptions, created_at, updated_at
- **FR-PP-002**: System MUST enforce UNIQUE constraint on (user_id, chapter_slug) to prevent duplicate preferences
- **FR-PP-003**: System MUST index (user_id, chapter_slug) for fast preference retrieval (<50ms)
- **FR-PP-004**: Saving chapter personalization MUST create or update (upsert) record in ChapterPreferences table
- **FR-PP-005**: Clicking "Reset to Default" MUST delete the record from ChapterPreferences table
- **FR-PP-006**: System MUST track created_at and updated_at timestamps for each preference
- **FR-PP-007**: System MUST retain chapter preferences indefinitely (unless user deletes account or explicitly resets)

#### Preference Application (FR-PA-xxx)

- **FR-PA-001**: When a logged-in user asks a chatbot question, system MUST detect which chapter the question is about
- **FR-PA-002**: If the chapter has custom personalization, system MUST retrieve chapter preferences from database (<50ms)
- **FR-PA-003**: System MUST translate chapter preferences into personalization parameters that override global profile parameters:
  - Depth="Overview" → reduce detail level, summarize concepts
  - Depth="Deep" → increase detail level, include edge cases, advanced features
  - Focus="Software" → prioritize software/simulation examples
  - Focus="Hardware" → prioritize hardware deployment examples
  - Assumptions="Beginner-Friendly" → include prerequisite explanations
  - Assumptions="Assumes Prior Knowledge" → skip prerequisites
- **FR-PA-004**: Overridden parameters MUST take precedence over global profile parameters when generating chatbot response
- **FR-PA-005**: If a user has NOT personalized a chapter, system MUST use global profile parameters (from Authentication & Profiling feature)
- **FR-PA-006**: System MUST cache chapter preferences per user (expire on preference update or 1 hour, whichever comes first)

#### Chapter Context Detection (FR-CD-xxx)

- **FR-CD-001**: System MUST infer chapter context from:
  - User is viewing a specific chapter page when asking question (URL contains chapter slug)
  - Question references chapter title or concepts unique to that chapter
  - User explicitly specifies chapter (e.g., "In the ROS 2 Launch Files chapter, ...")
- **FR-CD-002**: If chapter context is ambiguous, system MUST default to global profile parameters
- **FR-CD-003**: If user asks cross-chapter question, system MUST use global profile parameters (no single chapter personalization applies)

#### Personalized Chapters Management (FR-PC-xxx)

- **FR-PC-001**: System MUST provide "My Personalized Chapters" page accessible from user profile menu
- **FR-PC-002**: "My Personalized Chapters" page MUST list all chapters the user has personalized, showing: chapter title, module name, depth, focus, assumptions settings
- **FR-PC-003**: List MUST be paginated (25 chapters per page) if user has >25 personalizations
- **FR-PC-004**: Each chapter in the list MUST have "Edit" button to open personalization modal
- **FR-PC-005**: Each chapter in the list MUST have "Reset" button to remove personalization
- **FR-PC-006**: Clicking chapter title MUST navigate to that chapter page

#### Export/Import (FR-EI-xxx) - Optional for MVP

- **FR-EI-001**: System SHOULD provide "Export Personalization Settings" button in profile menu
- **FR-EI-002**: Export MUST generate JSON file with format: `{"chapter_slug": {"depth": "deep", "focus": "software", "assumptions": "advanced"}, ...}`
- **FR-EI-003**: System SHOULD provide "Import Personalization Settings" button in profile menu
- **FR-EI-004**: Import MUST validate JSON file format and reject invalid files with clear error message
- **FR-EI-005**: Import MUST prompt user to choose: "Overwrite existing" or "Merge (keep highest customization)"
- **FR-EI-006**: Import MUST apply all valid settings from file to user's account

---

## Success Criteria

### Measurable Outcomes

#### Adoption Success (SC-AS-xxx)

- **SC-AS-001**: >60% of users who discover the "Personalize Chapter" feature use it on at least one chapter within their first week (measured via analytics)
- **SC-AS-002**: >30% of active users personalize at least 3 chapters within first month (measured via database query)
- **SC-AS-003**: Average number of personalized chapters per user who uses feature: >4 (measured over 3 months)

#### Effectiveness Success (SC-ES-xxx)

- **SC-ES-001**: Users who apply chapter personalization complete chapter exercises 15% faster than those using default settings (measured via time tracking on 50 users)
- **SC-ES-002**: Users with personalized chapters report >75% satisfaction with "content matches my learning goals for this chapter" (measured via survey)
- **SC-ES-003**: <5% of users reset a chapter personalization within 24 hours of setting it (indicates settings were appropriate, measured via database logs)

#### Performance Success (SC-PS-xxx)

- **SC-PS-001**: Chapter preference retrieval completes in <50ms (p95 latency, measured in production)
- **SC-PS-002**: Personalization modal opens and displays current settings in <500ms (p95 latency, measured client-side)
- **SC-PS-003**: Saving personalization completes in <200ms (p95 latency, measured round-trip)

#### UI/UX Success (SC-UX-xxx)

- **SC-UX-001**: >85% of users can successfully personalize a chapter without help or instructions (measured via unmoderated user testing with 20 participants)
- **SC-UX-002**: Personalization modal is rated >4.0/5.0 for ease of use (measured via in-modal feedback widget)
- **SC-UX-003**: Visual indicator for personalized chapters is noticed by >80% of users (measured via eye-tracking or survey)

---

## Constraints & Non-Goals

### Technical Constraints

1. **Authentication Dependency**: Feature is only available to logged-in users. Non-logged-in users see no personalization controls.
2. **Chapter Slug Stability**: Feature assumes chapter slugs are stable. If slugs change frequently, migration scripts required.
3. **Chapter Context Detection**: Relies on heuristics (URL, question content). May occasionally misidentify chapter context.
4. **Database Performance**: Must maintain <50ms preference retrieval. Requires proper indexing on (user_id, chapter_slug).

### Scope Constraints

**In Scope**:
- Per-chapter customization of depth, example focus, and assumptions
- UI controls (button, modal) for setting preferences
- Preference persistence in database
- Preference application to chatbot responses
- Visual indicators for personalized chapters
- "My Personalized Chapters" management page
- Export/import (optional for MVP)

**Out of Scope (Non-Goals)**:
- Personalization of chapter content itself (e.g., reordering sections, hiding paragraphs) - chatbot only
- Personalization of chapter layout or visual design
- Sharing personalization settings with other users (social feature)
- AI-recommended personalization settings (e.g., "We think you'd prefer Depth=Deep for this chapter")
- Per-section or per-paragraph personalization (chapter-level only)
- Personalization history or version control (only current settings stored)

### Constitutional Non-Negotiables

1. **Agent Behavior Rule 4**: PersonalizationAgent must respect chapter-specific preferences, but must NOT sacrifice accuracy (e.g., oversimplifying to point of incorrectness).
2. **Retrieval-Augmented Learning (Pillar III)**: Personalization affects presentation, not grounding. Even "Overview" depth must cite sources.
3. **Open & Reproducible (Pillar IV)**: Chapter preference schemas and application logic must be documented and auditable.

---

## Dependencies & Risks

### External Dependencies

1. **Authentication & User Profiling Feature** (Critical)
   - Risk: If auth feature is delayed, this feature is blocked
   - Mitigation: Develop in parallel once auth API contracts are defined, use mock auth for testing

2. **Neon Serverless Postgres** (Critical)
   - Risk: Database connection limits or latency issues
   - Mitigation: Optimize queries with indexing, implement connection pooling, cache preferences aggressively

3. **Base Chatbot System** (Critical)
   - Risk: Chatbot must accept chapter-specific personalization parameters
   - Mitigation: Define clear API contract for parameter passing, ensure backward compatibility with global-only parameters

### Technical Risks

1. **Chapter Context Misidentification**
   - Risk: Chatbot applies wrong chapter's personalization or defaults to global when chapter context exists
   - Mitigation: Log all context detection decisions, allow user to specify chapter explicitly ("For the ROS 2 chapter..."), user feedback loop

2. **Personalization Parameter Conflicts**
   - Risk: Chapter settings + global settings create contradictory parameters
   - Mitigation: Define clear precedence rules (chapter overrides global for matching parameters, global fills gaps), document resolution logic

3. **UI Complexity**
   - Risk: Too many personalization options overwhelm users
   - Mitigation: Limit to 3 dimensions (depth, focus, assumptions), use presets ("Quick Learner" = Overview + Software + Assumes Prior), user testing

4. **Performance Degradation**
   - Risk: Retrieving chapter preferences adds latency to chatbot responses
   - Mitigation: Cache aggressively, optimize database queries, parallelize preference retrieval with other chatbot operations

### User Experience Risks

1. **Feature Discoverability**
   - Risk: Users don't notice "Personalize Chapter" button
   - Mitigation: Onboarding tooltip after user completes profile setup ("Tip: You can customize each chapter's depth and examples"), prominent button placement, A/B test different designs

2. **Over-Personalization**
   - Risk: Users personalize too many chapters with extreme settings, lose coherent learning path
   - Mitigation: Warn if >10 chapters personalized to extremes ("You've set 10+ chapters to 'Overview'. Consider 'Balanced' for deeper learning."), recommend balanced defaults

3. **Preference Staleness**
   - Risk: User's learning goals change but they forget to update chapter personalizations
   - Mitigation: Prompt review every 3 months ("Your chapter personalizations are 3 months old. Still match your goals?"), allow bulk reset

---

## Acceptance Checklist

### UI Implementation
- [ ] "Personalize Chapter" button appears on all chapter pages for logged-in users
- [ ] Button is hidden for non-logged-in users
- [ ] Clicking button opens personalization modal
- [ ] Modal displays three controls: Depth, Example Focus, Assumptions
- [ ] Controls show current settings pre-selected (global defaults if not personalized)
- [ ] "Save" button persists changes and closes modal
- [ ] "Reset to Default" button removes personalization with confirmation dialog
- [ ] "Cancel" button closes modal without saving
- [ ] Visual indicator (gear icon with badge) appears on personalized chapters
- [ ] Modal is responsive (works on desktop, tablet, mobile)

### Preference Persistence
- [ ] ChapterPreferences table created with correct schema
- [ ] UNIQUE constraint on (user_id, chapter_slug) enforced
- [ ] Index on (user_id, chapter_slug) created
- [ ] Saving personalization creates or updates record (upsert)
- [ ] Reset to Default deletes record
- [ ] Timestamps (created_at, updated_at) tracked correctly

### Preference Application
- [ ] Chapter context detected correctly from URL (tested with 10 chapters)
- [ ] Chapter preferences retrieved in <50ms (p95 latency)
- [ ] Chapter preferences override global profile parameters correctly
- [ ] Chatbot responses reflect Depth="Deep" setting (tested)
- [ ] Chatbot responses reflect Focus="Hardware" setting (tested)
- [ ] Chatbot responses reflect Assumptions="Beginner-Friendly" setting (tested)
- [ ] Unpersonalized chapters use global profile parameters (tested)
- [ ] Chapter preferences cached (1 hour or until update)

### Management Page
- [ ] "My Personalized Chapters" page accessible from profile menu
- [ ] Page lists all personalized chapters with settings
- [ ] List is paginated (25 per page)
- [ ] "Edit" button opens personalization modal for that chapter
- [ ] "Reset" button removes personalization
- [ ] Clicking chapter title navigates to chapter page

### Export/Import (Optional for MVP)
- [ ] "Export Personalization Settings" downloads JSON file
- [ ] Exported JSON includes all chapter slugs and settings
- [ ] "Import Personalization Settings" accepts JSON file
- [ ] Import validates file format and rejects invalid files
- [ ] Import prompts for overwrite vs merge strategy
- [ ] Import applies all valid settings

### Success Criteria Validation
- [ ] >60% of users who discover feature use it within first week
- [ ] >30% of active users personalize at least 3 chapters within first month
- [ ] Users with personalized chapters complete exercises 15% faster
- [ ] Users report >75% satisfaction with "matches learning goals"
- [ ] <5% of users reset personalization within 24 hours
- [ ] Preference retrieval <50ms (p95)
- [ ] Modal opens in <500ms (p95)
- [ ] Save completes in <200ms (p95)
- [ ] >85% of users can personalize without help (user testing)
- [ ] Modal rated >4.0/5.0 for ease of use

---

## Next Steps

1. **Database Schema**: Finalize ChapterPreferences table structure and indexing strategy
2. **UI Design**: Create mockups for personalization modal and visual indicators, conduct user testing
3. **API Contracts**: Define chapter personalization parameters and how they integrate with PersonalizationAgent
4. **Context Detection Logic**: Implement and test chapter context inference from URLs and question content
5. **Caching Strategy**: Design cache invalidation and TTL for chapter preferences
6. **Planning Phase**: Run `/sp.plan` to design chapter personalization architecture
7. **Implementation**: Execute tasks with this spec as authoritative reference
8. **A/B Testing**: Measure impact of chapter personalization on learning efficiency and satisfaction

---

**End of Specification**
