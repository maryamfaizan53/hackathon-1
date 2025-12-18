# Feature Specification: Urdu Translation

**Feature Branch**: `005-urdu-translation`
**Created**: 2025-12-17
**Status**: Draft
**Points**: +50 (Bonus Feature)
**Input**: "Provide chapter-level Urdu translation with technical accuracy, caching, and robotics-specific glossary"

**Constitutional Compliance**: Adheres to Quality Bar (Section 10 - technical accuracy) and expands accessibility while maintaining meaning preservation.

---

## Executive Summary

This feature enables Urdu-speaking learners to access course content in their native language while preserving technical accuracy for robotics terminology.

**Key Components**:
1. **User-Triggered Translation**: "Translate to Urdu" button on each chapter for logged-in users
2. **Professional Translation API**: DeepL or Google Cloud Translation with custom robotics glossary
3. **Translation Caching**: Store translated chapters in database to avoid redundant API calls
4. **Technical Term Preservation**: Keep robotics terms (ROS 2, URDF, Isaac Sim) in English or use approved transliterations
5. **Code Preservation**: Code snippets remain untranslated
6. **Version Tracking**: Detect when original content updates and mark translations as outdated

**Value Proposition**: Expands accessibility to Urdu-speaking learners (~230M speakers worldwide) while demonstrating commitment to global inclusivity.

**Dependencies**:
- Translation API (DeepL or Google Cloud Translation)
- Neon Serverless Postgres (translation cache storage)
- Authentication system (logged-in users only)

---

## User Scenarios & Testing

### User Story 1 - Translate Chapter to Urdu (Priority: P1)

An Urdu-speaking learner wants to read the "Physical AI Foundations" chapter in Urdu to better understand complex concepts in their native language.

**Independent Test**: Log in, navigate to chapter, click "Translate to Urdu", wait for translation, verify: (1) explanatory text is in Urdu, (2) technical terms like "embodied intelligence" are preserved or transliterated correctly, (3) code snippets remain in English.

**Acceptance Scenarios**:
1. **Given** a logged-in user is reading any chapter, **When** they click "Translate to Urdu", **Then** translation initiates with loading indicator showing progress
2. **Given** translation completes successfully, **When** page refreshes, **Then** chapter content displays in Urdu with technical terms preserved (e.g., "ROS 2 node" stays "ROS 2 node" or uses approved transliteration)
3. **Given** a chapter contains code snippets, **When** it's translated, **Then** code remains in English with only surrounding comments translated
4. **Given** a chapter contains diagrams with text labels, **When** it's translated, **Then** diagram alt-text is translated but embedded text in images remains English (note added: "Diagram labels in English")
5. **Given** translation is cached, **When** another user requests Urdu for the same chapter, **Then** cached translation is served (<1s load time, no API call)

---

### User Story 2 - Switch Back to English (Priority: P1)

A user viewing a translated chapter wants to quickly compare the Urdu and English versions or switch back to original.

**Independent Test**: While viewing Urdu translation, click "View in English", verify instant switch to original content without reload delay.

**Acceptance Scenarios**:
1. **Given** a user is viewing a chapter in Urdu, **When** they click "View in English", **Then** the original English content is displayed immediately (no re-translation, instant switch)
2. **Given** a user switches to English, **When** they click "Translate to Urdu" again, **Then** cached translation is served (no re-translation unless content updated)
3. **Given** a user switches between languages multiple times, **When** they navigate away and return, **Then** the system remembers their last language choice for that chapter (session-based)

---

### User Story 3 - Handle Outdated Translations (Priority: P2)

A chapter's English content is updated after being translated to Urdu. The user needs to know the translation may be outdated.

**Independent Test**: Translate a chapter, update original English content, return to translated version, verify warning appears: "Translation may be outdated. Original content updated on [date]. Re-translate?"

**Acceptance Scenarios**:
1. **Given** a chapter's English content is updated (content_hash changes), **When** a user views the cached Urdu translation, **Then** they see a banner "Translation may be outdated. Original content updated on [date]. Click here to re-translate."
2. **Given** a user clicks "Re-translate" on outdated translation, **When** new translation completes, **Then** cache is updated with new translation and timestamp
3. **Given** original content has minor updates (typo fixes), **When** the change is <5% of content, **Then** translation is marked "likely still accurate" but re-translate option still available

---

### User Story 4 - Glossary Consistency (Priority: P2)

Technical terms like "reinforcement learning", "URDF", "TensorRT" must be consistently translated or transliterated across all chapters.

**Independent Test**: Translate two chapters containing "reinforcement learning". Verify both use the same Urdu term/transliteration and it's technically accurate.

**Acceptance Scenarios**:
1. **Given** a robotics-specific glossary is defined with 100+ terms, **When** any term appears in translation, **Then** the approved Urdu equivalent or transliteration is used consistently
2. **Given** a term has no approved glossary entry, **When** it's encountered, **Then** it's kept in English and flagged for glossary addition
3. **Given** a term has multiple valid translations, **When** it appears in different contexts, **Then** context-appropriate translation is selected (e.g., "node" → "نوڈ" in ROS context, different in graph theory context)
4. **Given** a new glossary entry is added, **When** past translations are reviewed, **Then** they can be batch-updated to use new approved term

---

### Edge Cases

- **What happens when translation API rate limit is hit?** Queue request, display estimated wait time, prioritize by user account tier (if applicable). Send email when translation ready.
- **What happens when a chapter is >10,000 words (API limit)?** Chunk chapter into sections, translate separately, stitch together, ensure glossary consistency across chunks.
- **What happens when code comments include Urdu-specific characters?** Preserve original comments (don't translate code comments to avoid confusion).
- **What happens when a user reports incorrect translation?** Provide "Report Translation Issue" button, log feedback with specific text highlighted, queue for human review.
- **What happens when DeepL API returns poor quality translation?** Fallback to Google Cloud Translation, compare quality scores, use higher quality version, log for monitoring.

---

## Requirements

### Functional Requirements

#### Translation Trigger (FR-TT-xxx)
- **FR-TT-001**: System MUST display "Translate to Urdu" button on every chapter page for logged-in users
- **FR-TT-002**: Button MUST be hidden for non-logged-in users (encourage signup)
- **FR-TT-003**: Clicking button MUST initiate translation with loading indicator (progress percentage if possible)
- **FR-TT-004**: System MUST check cache first; only call translation API if no cached version exists

#### Translation Processing (FR-TP-xxx)
- **FR-TP-001**: System MUST use DeepL API (primary) or Google Cloud Translation API (fallback) with custom robotics glossary
- **FR-TP-002**: System MUST preserve technical terms in English using glossary of 100+ robotics terms (ROS 2, URDF, Isaac Sim, etc.)
- **FR-TP-003**: System MUST preserve code snippets untranslated (detect code blocks via Markdown fences)
- **FR-TP-004**: System MUST translate inline comments in code ONLY if they're full sentences, not technical annotations
- **FR-TP-005**: System MUST chunk chapters >10,000 words into sections, translate separately, stitch together
- **FR-TP-006**: System MUST compute content_hash (SHA-256) of original content for version tracking
- **FR-TP-007**: System MUST store translated content in TranslationCache table with original_content_hash, translated_content, translation_timestamp, translation_api_used

#### Translation Display (FR-TD-xxx)
- **FR-TD-001**: System MUST display translated content in same layout as original (preserve headings, lists, emphasis)
- **FR-TD-002**: System MUST display "View in English" button when showing translated content
- **FR-TD-003**: Clicking "View in English" MUST instantly switch to original (no page reload)
- **FR-TD-004**: System MUST remember user's language choice per chapter in session storage
- **FR-TD-005**: System MUST display warning banner when translation is outdated (original content_hash != cached original_content_hash)

#### Glossary Management (FR-GM-xxx)
- **FR-GM-001**: System MUST maintain robotics glossary as JSON file or database table with fields: english_term, urdu_equivalent, transliteration, context_notes
- **FR-GM-002**: Glossary MUST include minimum 100 terms: ROS 2, URDF, Gazebo, Isaac Sim, TensorRT, SLAM, LIDAR, IMU, PID, Kalman filter, etc.
- **FR-GM-003**: System MUST allow admin/author to add glossary entries via UI or API
- **FR-GM-004**: System MUST log untranslated terms (terms not in glossary) for review and potential glossary additions
- **FR-GM-005**: When glossary is updated, system SHOULD provide option to batch-update existing translations

#### Quality & Cost Management (FR-QC-xxx)
- **FR-QC-001**: System MUST track translation API usage and costs per month
- **FR-QC-002**: System MUST set hard spending cap at $50/month (configurable)
- **FR-QC-003**: When approaching cap ($45/month), system MUST send alert and throttle non-priority translations
- **FR-QC-004**: System MUST log all translation requests with: chapter_slug, user_id, api_used, cost_estimate, success/failure
- **FR-QC-005**: System MUST allow users to report translation issues via "Report Translation Issue" button
- **FR-QC-006**: Reported issues MUST be logged with highlighted text and user comment for human review

---

## Success Criteria

### Measurable Outcomes

#### Translation Quality (SC-TQ-xxx)
- **SC-TQ-001**: Urdu translations preserve technical meaning in >95% of cases (measured via bilingual expert review of 10 sample chapters)
- **SC-TQ-002**: Technical terms remain in English or use approved transliterations in >98% of cases (automated validation)
- **SC-TQ-003**: Code snippets remain untranslated in 100% of cases (automated validation)
- **SC-TQ-004**: Urdu-speaking users rate translations "helpful for understanding" in >75% of cases (sample size: 30 users over 3 months)

#### Translation Performance (SC-TP-xxx)
- **SC-TP-001**: Cached translations load in <1 second (p95 latency)
- **SC-TP-002**: New translations complete within 30 seconds for average chapter (5,000 words) (p95 latency)
- **SC-TP-003**: Cache hit rate >80% after first month (most users view already-translated chapters)

#### Cost Efficiency (SC-CE-xxx)
- **SC-CE-001**: Total translation API costs remain <$50/month for expected usage (100 translation requests/month)
- **SC-CE-002**: Average cost per chapter translation <$0.50 (measured via API usage bills)

#### Adoption & Engagement (SC-AE-xxx)
- **SC-AE-001**: >40% of Urdu-speaking users (detected via browser language or profile) use translation feature at least once
- **SC-AE-002**: Users who translate one chapter translate an average of >3 additional chapters (engagement metric)

---

## Constraints & Non-Goals

### Technical Constraints
1. **Translation API Limits**: DeepL free tier (500,000 chars/month), Google Cloud ($20/1M chars). Must monitor usage.
2. **Glossary Size**: Custom glossaries limited to ~10,000 terms (API constraints). Must prioritize robotics-specific terms.
3. **Authentication Required**: Translation only for logged-in users to manage costs and track usage.

### Scope Constraints

**In Scope**:
- Chapter-level Urdu translation
- Technical term preservation via glossary
- Translation caching
- Outdated translation detection
- User-triggered translation (not automatic)
- Quality reporting mechanism

**Out of Scope**:
- Real-time translation as user scrolls
- Translation of user-generated content (forum posts, comments)
- Languages beyond Urdu (can be added later via constitutional amendment)
- Machine translation of diagrams/images
- Audio/speech translation

---

## Acceptance Checklist

### Translation Implementation
- [ ] "Translate to Urdu" button on all chapter pages for logged-in users
- [ ] DeepL API integrated with custom robotics glossary
- [ ] Google Cloud Translation configured as fallback
- [ ] Code snippets remain untranslated (tested with 10 sample chapters)
- [ ] Technical terms preserved per glossary (tested with 20 terms)
- [ ] Chapters >10,000 words chunked and stitched correctly
- [ ] Translation cache stores content with hash, timestamp, API used
- [ ] "View in English" instant switch works
- [ ] Outdated translation warning appears when content updated
- [ ] Glossary contains 100+ robotics terms with Urdu equivalents
- [ ] Spending cap set at $50/month with alerts at $45
- [ ] "Report Translation Issue" button logs feedback

### Success Criteria Validation
- [ ] Translations preserve technical meaning in >95% of cases (expert review)
- [ ] Technical terms preserved in >98% of cases (automated test)
- [ ] Users rate translations >75% "helpful" (survey)
- [ ] Cached translations load in <1s (p95)
- [ ] New translations complete in <30s for avg chapter (p95)
- [ ] Cache hit rate >80% after first month
- [ ] Costs <$50/month
- [ ] >40% of Urdu-speaking users try feature

---

**End of Specification**
