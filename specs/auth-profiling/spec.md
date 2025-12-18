# Feature Specification: Authentication & User Profiling

**Feature Branch**: `003-auth-profiling`
**Created**: 2025-12-17
**Status**: Draft
**Points**: +50 (Bonus Feature)
**Input**: "Implement Signup and Signin using Better-Auth with user profile collection (software experience, hardware access, robotics background) to personalize chatbot explanations and examples"

**Constitutional Compliance**: Adheres to Retrieval-Augmented Learning pillar (Constitution Section 3.III) by enabling personalization, and Agent Behavior Rules (Section 9) by respecting user background and preferences.

---

## Executive Summary

This feature implements secure authentication and user profiling to enable personalized learning experiences. The system consists of:

1. **Better-Auth Integration**: Secure signup/signin with email verification and password reset
2. **User Profile System**: Collect and store software experience, hardware access, and robotics background during onboarding
3. **UserProfileAgent**: Interpret user profiles to generate personalization parameters
4. **PersonalizationAgent**: Adapt chatbot responses based on user profile (adjust complexity, prioritize example types, modify assumptions)
5. **Profile Management**: Allow users to update profiles and track how personalization affects their learning

**Value Proposition**: Improves learning efficiency by 20%+ through tailored explanations that match learner's experience level and hardware constraints.

**Dependencies**:
- Better-Auth library (authentication framework)
- Neon Serverless Postgres (user data storage)
- OpenAI API (PersonalizationAgent intelligence)
- Base chatbot system (to receive personalization parameters)

---

## User Scenarios & Testing

### User Story 1 - New User Onboarding (Priority: P1)

A new learner wants to create an account and provide their background so the course content is tailored to their needs.

**Why this priority**: Core user acquisition flow. Without smooth signup and profile collection, users cannot access personalization benefits.

**Independent Test**: Navigate to signup page, enter email "test@example.com", password "SecurePass123!", provide profile data (Software: "Advanced", Hardware: "RTX GPU", Robotics: "Student"), verify email, and log in. Confirm user profile is stored correctly and chatbot responses reflect advanced software assumptions and GPU-based examples.

**Acceptance Scenarios**:

1. **Given** a new visitor lands on the course website, **When** they click "Sign Up", **Then** they see a registration form with fields: email, password, confirm password
2. **Given** a user fills out registration form with valid data, **When** they submit, **Then** they see "Verification email sent to [email]. Please check your inbox." and receive an email with verification link
3. **Given** a user clicks the verification link in their email, **When** the link is valid and not expired (<24 hours old), **Then** their email is marked as verified and they are redirected to profile setup
4. **Given** a newly verified user is on profile setup page, **When** they see profile questions, **Then** they must answer: "What is your software experience?" (Beginner/Intermediate/Advanced), "What hardware do you have access to?" (RTX GPU/Jetson Orin/Cloud Only/None), "What is your robotics background?" (None/Student/Professional/Researcher)
5. **Given** a user completes profile setup, **When** they submit, **Then** their profile is saved to database and they are redirected to course homepage with "Welcome, [name]! Your learning experience is personalized." message
6. **Given** a user tries to sign up with an already registered email, **When** they submit, **Then** they see error "An account with this email already exists. Please sign in or reset your password."

---

### User Story 2 - User Sign In (Priority: P1)

A returning learner wants to sign in to access their personalized learning experience.

**Why this priority**: Essential for returning users to access saved progress and personalization settings.

**Independent Test**: Navigate to signin page, enter registered email and password, successfully log in, verify session is active and user profile data is loaded.

**Acceptance Scenarios**:

1. **Given** a returning user lands on the course website, **When** they click "Sign In", **Then** they see a login form with fields: email, password, and "Forgot password?" link
2. **Given** a user enters correct email and password, **When** they submit, **Then** they are logged in, session token is created, and they are redirected to the page they were viewing before signin (or homepage)
3. **Given** a user enters incorrect password, **When** they submit, **Then** they see error "Incorrect email or password. Please try again."
4. **Given** a user enters an email that doesn't exist, **When** they submit, **Then** they see error "Incorrect email or password. Please try again." (same message for security)
5. **Given** a logged-in user refreshes the page, **When** the page reloads, **Then** their session persists and they remain logged in (session token valid for 30 days)
6. **Given** a logged-in user clicks "Sign Out", **When** the action completes, **Then** their session is invalidated and they see non-personalized content

---

### User Story 3 - Password Reset (Priority: P2)

A user forgot their password and wants to reset it securely.

**Why this priority**: Important for user retention (don't lose access to accounts), but less critical than core signup/signin flows.

**Independent Test**: Click "Forgot password?", enter email, receive reset email, click reset link, enter new password, successfully log in with new password.

**Acceptance Scenarios**:

1. **Given** a user clicks "Forgot password?" on signin page, **When** they see the password reset form, **Then** they are prompted to enter their email address
2. **Given** a user enters their registered email, **When** they submit, **Then** they see "If an account exists with that email, a password reset link has been sent." (same message whether email exists or not, for security)
3. **Given** a user receives a password reset email, **When** they click the reset link within 1 hour, **Then** they are redirected to a page to enter a new password
4. **Given** a user enters a new password (meeting complexity requirements), **When** they submit, **Then** their password is updated, old password becomes invalid, and they see "Password updated successfully. Please sign in."
5. **Given** a user clicks a password reset link that is >1 hour old, **When** they access it, **Then** they see "This reset link has expired. Please request a new one."
6. **Given** a user sets a new password, **When** they try to reset again using the same link, **Then** they see "This reset link has already been used. Please request a new one if needed."

---

### User Story 4 - Profile Update (Priority: P2)

A logged-in user acquired new hardware (Jetson Orin) and wants to update their profile to get edge deployment examples.

**Why this priority**: Enables users to keep their profiles current as their learning context changes. Important for long-term engagement.

**Independent Test**: Log in, navigate to "Profile Settings", change hardware from "None" to "Jetson Orin", save, ask chatbot about deployment, verify response includes Jetson-specific examples.

**Acceptance Scenarios**:

1. **Given** a logged-in user clicks their profile icon/name, **When** they select "Profile Settings", **Then** they see their current profile data with editable fields
2. **Given** a user updates any profile field (software experience, hardware access, robotics background), **When** they click "Save Changes", **Then** the updated profile is persisted to database and they see "Profile updated successfully"
3. **Given** a user updates their hardware from "Cloud Only" to "Jetson Orin", **When** they interact with the chatbot after saving, **Then** chatbot responses prioritize Jetson Orin deployment examples
4. **Given** a user updates their software experience from "Beginner" to "Intermediate", **When** they interact with the chatbot after saving, **Then** chatbot responses assume more Python/programming knowledge and skip basic explanations
5. **Given** a user views their profile settings, **When** they see "Last updated: [date]", **Then** the date reflects when they last modified their profile
6. **Given** the system detects a user's profile is >3 months old, **When** the user logs in, **Then** they see a prompt "Has your hardware or experience changed? Update your profile for better recommendations."

---

### User Story 5 - Personalized Chatbot Responses (Priority: P1)

A logged-in user with "Beginner" software experience asks the chatbot "How do I create a ROS 2 node?" and expects beginner-friendly explanations including Python basics.

**Why this priority**: Core value proposition of the feature. Personalization must demonstrably improve learning experience.

**Independent Test**: Create two test accounts: (1) Beginner/No Hardware, (2) Advanced/RTX GPU. Ask both the same question "Explain ROS 2 publishers". Compare responses. Beginner response should include Python fundamentals and simulation examples. Advanced response should skip basics and include GPU-accelerated examples.

**Acceptance Scenarios**:

1. **Given** a logged-in user with "Beginner" software experience asks a question, **When** the chatbot generates a response, **Then** it includes explanations of programming concepts (e.g., "In Python, a class is...") and assumes minimal prior knowledge
2. **Given** a logged-in user with "Advanced" software experience asks the same question, **When** the chatbot generates a response, **Then** it skips basic programming explanations and assumes familiarity with concepts like classes, callbacks, async/await
3. **Given** a logged-in user with "No Hardware" access asks about deployment, **When** the chatbot responds, **Then** it prioritizes simulation-based examples (Gazebo, Isaac Sim) and cloud alternatives, explicitly noting "Since you indicated no hardware access..."
4. **Given** a logged-in user with "Jetson Orin" access asks about deployment, **When** the chatbot responds, **Then** it includes Jetson-optimized commands (e.g., `jtop` for monitoring, TensorRT for inference) and edge-specific considerations
5. **Given** a logged-in user with "Professional" robotics background asks about a concept, **When** the chatbot responds, **Then** it uses industry terminology without over-explaining and may reference production systems or standards
6. **Given** a non-logged-in user asks a question, **When** the chatbot responds, **Then** it provides a balanced response assuming intermediate experience and generic hardware, with a note "Sign in for personalized answers"

---

### User Story 6 - UserProfileAgent Interpretation (Priority: P2)

The PersonalizationAgent needs to understand what "Beginner software + RTX GPU" means in terms of specific personalization parameters.

**Why this priority**: Backend intelligence that powers personalization. Critical for accurate adaptation but not directly user-facing.

**Independent Test**: Invoke UserProfileAgent with user profile {software: "Beginner", hardware: "RTX GPU", robotics: "None"}. Verify output includes parameters like {skip_python_basics: false, assume_cuda_knowledge: false, prioritize_simulation: true, include_hardware_warnings: true}.

**Acceptance Scenarios**:

1. **Given** a user profile with software experience "Beginner", **When** UserProfileAgent interprets it, **Then** it sets parameters: skip_python_basics=false, skip_programming_concepts=false, provide_detailed_comments=true
2. **Given** a user profile with software experience "Advanced", **When** UserProfileAgent interprets it, **Then** it sets parameters: skip_python_basics=true, skip_programming_concepts=true, assume_familiarity_with=[list of advanced concepts]
3. **Given** a user profile with hardware "RTX GPU", **When** UserProfileAgent interprets it, **Then** it sets parameters: can_run_gpu_examples=true, prioritize_local_deployment=true, mention_tensorrt=true
4. **Given** a user profile with hardware "None", **When** UserProfileAgent interprets it, **Then** it sets parameters: prioritize_simulation=true, prioritize_cloud=true, avoid_local_deployment=true, include_hardware_acquisition_tips=true
5. **Given** a user profile with robotics background "Professional", **When** UserProfileAgent interprets it, **Then** it sets parameters: use_industry_terminology=true, reference_standards=true, skip_toy_examples=true
6. **Given** a user profile with robotics background "None", **When** UserProfileAgent interprets it, **Then** it sets parameters: provide_context_for_robotics_terms=true, include_motivation_for_concepts=true, start_from_first_principles=true

---

### Edge Cases

#### Authentication Edge Cases
- **What happens when a user tries to verify email with an expired token (>24 hours)?** Display "Verification link expired. Please sign up again or contact support."
- **What happens when a user tries to sign in before verifying email?** Display "Please verify your email address. Check your inbox or click here to resend verification email."
- **What happens when a user's session token is compromised (detected via unusual activity)?** Invalidate all sessions for that user, send security alert email, require password reset on next signin.
- **What happens when Better-Auth library has a security vulnerability?** Follow Better-Auth security advisories, apply patches within 24 hours, invalidate all sessions if critical, notify users via email if data exposure risk.

#### Profile Edge Cases
- **What happens when a user selects "Advanced" software but "None" robotics background?** Valid combination (experienced programmer new to robotics). Chatbot assumes programming proficiency but explains robotics concepts from scratch.
- **What happens when a user has multiple hardware options (RTX GPU AND Jetson Orin)?** Allow multiple selections in future version. For MVP, prompt user "Select your primary hardware for personalized examples" and allow secondary selection in advanced settings.
- **What happens when a user's profile data is missing or corrupted?** Treat as non-logged-in user (balanced responses), display banner "Please update your profile for personalized learning."

#### Personalization Edge Cases
- **What happens when UserProfileAgent generates contradictory parameters?** Built-in conflict resolution: software experience takes precedence for code complexity, hardware takes precedence for deployment examples, robotics background takes precedence for terminology depth.
- **What happens when a user's profile indicates "Beginner" but they ask advanced questions consistently?** Track question complexity over time, prompt after 10 advanced questions: "It looks like you're ready for more advanced content. Update your profile to 'Intermediate'?"
- **What happens when chatbot response would be too different from non-personalized version (major information omitted)?** Include optional "View full answer" toggle to show comprehensive version, with note "Simplified based on your profile."

#### Privacy & Security Edge Cases
- **What happens when a user requests data export (GDPR compliance)?** Provide JSON file with all user data (profile, chat history, preferences) within 48 hours.
- **What happens when a user requests account deletion?** Soft delete account (mark as deleted, retain 30 days for recovery), anonymize chat logs (remove user_id), hard delete after 30 days.
- **What happens when authentication system detects brute force attack (>5 failed logins in 5 minutes)?** Lock account for 15 minutes, send security alert email, require CAPTCHA on next signin attempt.

---

## Requirements

### Functional Requirements

#### Authentication Core (FR-AC-xxx)

- **FR-AC-001**: System MUST implement authentication using Better-Auth library following official best practices
- **FR-AC-002**: System MUST support user signup with email and password (min 8 characters, must include uppercase, lowercase, number)
- **FR-AC-003**: System MUST send email verification upon signup with secure token valid for 24 hours
- **FR-AC-004**: System MUST mark email as verified only after user clicks verification link with valid token
- **FR-AC-005**: System MUST prevent unverified users from accessing personalization features (can read content and use chatbot non-personalized)
- **FR-AC-006**: System MUST support user signin with email and password
- **FR-AC-007**: System MUST create session token upon successful signin, valid for 30 days (rolling expiration on activity)
- **FR-AC-008**: System MUST hash passwords using bcrypt or Argon2 (never store plaintext passwords)
- **FR-AC-009**: System MUST support password reset flow via email with secure token valid for 1 hour
- **FR-AC-010**: System MUST invalidate password reset token after use or expiration
- **FR-AC-011**: System MUST support user signout (invalidate session token)
- **FR-AC-012**: System MUST implement rate limiting on signin attempts (max 5 attempts per 5 minutes per email)

#### User Profile Management (FR-UP-xxx)

- **FR-UP-001**: System MUST collect user profile data during onboarding: software_experience (enum: beginner/intermediate/advanced), hardware_access (enum: rtx_gpu/jetson_orin/cloud_only/none), robotics_background (enum: none/student/professional/researcher)
- **FR-UP-002**: System MUST persist user profiles in Neon Serverless Postgres with indexed user_id for fast retrieval
- **FR-UP-003**: System MUST provide "Profile Settings" page where users can view and update all profile fields
- **FR-UP-004**: System MUST track profile update timestamps (created_at, updated_at)
- **FR-UP-005**: System MUST prompt users to review profile every 3 months via banner "Update your profile if your hardware or experience has changed"
- **FR-UP-006**: System MUST allow users to export their profile data as JSON (GDPR compliance)
- **FR-UP-007**: System MUST allow users to delete their account and profile data (soft delete with 30-day recovery window)

#### UserProfileAgent (FR-UPA-xxx)

- **FR-UPA-001**: System MUST provide `UserProfileAgent` that interprets user profiles into personalization parameters
- **FR-UPA-002**: `UserProfileAgent` MUST accept input: user_profile (object with software_experience, hardware_access, robotics_background)
- **FR-UPA-003**: `UserProfileAgent` MUST return output: personalization_parameters (object) including:
  - skip_python_basics (boolean)
  - skip_programming_concepts (boolean)
  - provide_detailed_comments (boolean)
  - can_run_gpu_examples (boolean)
  - prioritize_simulation (boolean)
  - prioritize_cloud (boolean)
  - prioritize_local_deployment (boolean)
  - use_industry_terminology (boolean)
  - provide_robotics_context (boolean)
- **FR-UPA-004**: `UserProfileAgent` MUST handle missing or null profile fields by defaulting to intermediate/balanced assumptions
- **FR-UPA-005**: `UserProfileAgent` MUST resolve contradictory parameters (e.g., beginner software + professional robotics) using defined precedence rules

#### PersonalizationAgent (FR-PA-xxx)

- **FR-PA-001**: System MUST provide `PersonalizationAgent` that adapts chatbot responses based on personalization parameters
- **FR-PA-002**: `PersonalizationAgent` MUST accept input: base_response (string), personalization_parameters (object from UserProfileAgent), query_context (string)
- **FR-PA-003**: `PersonalizationAgent` MUST return output: personalized_response (string) with adaptations applied
- **FR-PA-004**: When skip_python_basics=true, `PersonalizationAgent` MUST remove explanations of basic Python concepts (variables, loops, functions)
- **FR-PA-005**: When provide_detailed_comments=true, `PersonalizationAgent` MUST ensure code examples include line-by-line comments
- **FR-PA-006**: When can_run_gpu_examples=true, `PersonalizationAgent` MUST prioritize GPU-accelerated examples and mention performance benefits
- **FR-PA-007**: When prioritize_simulation=true, `PersonalizationAgent` MUST lead with simulation-based examples before hardware deployment
- **FR-PA-008**: When use_industry_terminology=true, `PersonalizationAgent` MUST use professional terms (e.g., "manipulator" instead of "robot arm") without over-explaining
- **FR-PA-009**: When provide_robotics_context=true, `PersonalizationAgent` MUST include motivations and real-world applications for concepts

#### Personalization Integration (FR-PI-xxx)

- **FR-PI-001**: Chatbot MUST detect if user is logged in before generating response
- **FR-PI-002**: For logged-in users, chatbot MUST retrieve user profile from database (<100ms)
- **FR-PI-003**: For logged-in users, chatbot MUST invoke UserProfileAgent to get personalization parameters
- **FR-PI-004**: For logged-in users, chatbot MUST invoke PersonalizationAgent to adapt response before displaying
- **FR-PI-005**: For non-logged-in users, chatbot MUST provide balanced response with note "Sign in for personalized answers tailored to your experience and hardware"
- **FR-PI-006**: Chatbot MUST cache personalization parameters for logged-in users (expire on profile update or 1 hour, whichever comes first)

#### Privacy & Security (FR-PS-xxx)

- **FR-PS-001**: System MUST comply with GDPR: provide data export, account deletion, clear privacy policy
- **FR-PS-002**: System MUST encrypt sensitive data at rest (passwords, session tokens)
- **FR-PS-003**: System MUST use HTTPS for all authentication endpoints
- **FR-PS-004**: System MUST implement CSRF protection on all state-changing requests (signup, signin, profile update)
- **FR-PS-005**: System MUST log security events (failed login attempts, password resets, account deletions) for audit
- **FR-PS-006**: System MUST anonymize chat logs when user deletes account (remove user_id, keep anonymized query/response for analytics)

---

## Success Criteria

### Measurable Outcomes

#### Authentication Success (SC-AS-xxx)

- **SC-AS-001**: Users can complete signup and email verification in <3 minutes (measured via user testing with 20 participants)
- **SC-AS-002**: Email verification emails arrive within 1 minute of signup (p95 latency)
- **SC-AS-003**: Signin success rate >95% for users with correct credentials (measured over 30 days)
- **SC-AS-004**: Password reset flow completes successfully in >95% of attempts (measured via tracking)
- **SC-AS-005**: Zero authentication-related security vulnerabilities detected in third-party security audit

#### Profile Management Success (SC-PM-xxx)

- **SC-PM-001**: >80% of users complete profile setup during onboarding (measured via signup analytics)
- **SC-PM-002**: >40% of users update their profile at least once within 6 months (measured via profile update logs)
- **SC-PM-003**: Profile data retrieval completes in <100ms (p95 latency, measured in production)

#### Personalization Success (SC-PS-xxx)

- **SC-PS-001**: Logged-in users report chatbot responses "match their experience level" in >80% of interactions (measured via post-interaction survey)
- **SC-PS-002**: Personalization improves user satisfaction scores by >20% compared to non-personalized responses (A/B test with 100 users)
- **SC-PS-003**: Logged-in users with "Beginner" profile receive responses with programming explanations in >90% of code-related queries (automated validation)
- **SC-PS-004**: Logged-in users with "Advanced" profile receive responses without basic programming explanations in >90% of code-related queries (automated validation)
- **SC-PS-005**: Logged-in users with "Jetson Orin" hardware receive Jetson-specific examples in >70% of deployment-related queries (automated validation)
- **SC-PS-006**: PersonalizationAgent completes response adaptation in <500ms (p95 latency, does not significantly slow chatbot responses)

#### Privacy & Security Success (SC-SEC-xxx)

- **SC-SEC-001**: Zero data breaches or unauthorized access incidents (measured continuously)
- **SC-SEC-002**: GDPR data export requests fulfilled within 48 hours in 100% of cases
- **SC-SEC-003**: Account deletion requests completed (soft delete) within 24 hours in 100% of cases
- **SC-SEC-004**: Brute force attack prevention triggers after 5 failed login attempts in 100% of test scenarios

---

## Constraints & Non-Goals

### Technical Constraints

1. **Better-Auth Dependency**: Must use Better-Auth library for authentication. Cannot build custom auth system (security risk and time-intensive).
2. **Email Delivery**: Requires email service (Resend, SendGrid, or similar) for verification and password reset emails. Free tier limits may require paid upgrade.
3. **Session Storage**: Session tokens stored in Neon Postgres. High concurrency may require connection pooling optimization.
4. **Profile Retrieval Performance**: Must retrieve user profile in <100ms to avoid slowing chatbot responses. Requires database indexing on user_id.

### Privacy & Compliance Constraints

1. **GDPR Compliance**: Must provide data export, account deletion, privacy policy, cookie consent (if using cookies for sessions).
2. **Password Storage**: Must NEVER store plaintext passwords. Must use bcrypt or Argon2 hashing.
3. **Session Security**: Session tokens must be cryptographically secure (UUIDs or JWTs with secret key).

### Scope Constraints

**In Scope**:
- Email/password authentication (Better-Auth)
- User profile collection (3 fields: software, hardware, robotics)
- Profile update capability
- UserProfileAgent and PersonalizationAgent
- Integration with chatbot for personalized responses
- GDPR compliance (data export, account deletion)

**Out of Scope (Non-Goals)**:
- Social login (Google, GitHub OAuth) - can be added later
- Two-factor authentication (2FA) - can be added later
- User profile photos or avatars
- User-to-user messaging or social features
- Detailed analytics dashboard for users (e.g., "You've completed 20% of the course")
- Personalization beyond chatbot responses (e.g., reordering chapters based on profile) - separate feature
- Multi-device session management (force logout from all devices)

### Constitutional Non-Negotiables

1. **Retrieval-Augmented Learning (Pillar III)**: Personalization enhances, but does not replace, grounding in course content. Even personalized responses must cite sources.
2. **Agent Behavior Rule 4**: PersonalizationAgent must respect user background and preferences, but must NOT dumb down content to the point of inaccuracy.
3. **Open & Reproducible (Pillar IV)**: User profile schemas, personalization parameters, and agent logic must be documented and auditable.

---

## Dependencies & Risks

### External Dependencies

1. **Better-Auth Library** (Critical)
   - Risk: Library bugs, security vulnerabilities, breaking changes
   - Mitigation: Pin to stable version, monitor security advisories, contribute to community if bugs found

2. **Email Service (Resend/SendGrid/similar)** (Critical)
   - Risk: Email delivery failures, spam filters, cost overruns
   - Mitigation: Use reputable service with high deliverability, implement email queue for retries, set spending cap

3. **Neon Serverless Postgres** (Critical)
   - Risk: Connection limits, storage limits on free tier
   - Mitigation: Implement connection pooling, monitor usage, upgrade plan if needed

4. **OpenAI API** (High)
   - Risk: API unavailable (UserProfileAgent and PersonalizationAgent fail)
   - Mitigation: Implement fallback to rule-based personalization if OpenAI unavailable, cache common parameter combinations

### Technical Risks

1. **Performance Degradation from Personalization**
   - Risk: Adding UserProfileAgent + PersonalizationAgent + database lookups slows chatbot responses unacceptably
   - Mitigation: Cache personalization parameters aggressively (1 hour TTL), optimize database queries (indexing), measure p95 latency continuously

2. **Over-Personalization (Information Loss)**
   - Risk: Personalized responses omit critical information (e.g., skipping Python basics when user actually needs them)
   - Mitigation: Include "View full answer" toggle, track user feedback ("This answer was too advanced/basic"), adjust profile prompts

3. **Profile Accuracy Drift**
   - Risk: Users' profiles become outdated but they don't update them (e.g., still marked "Beginner" after months of learning)
   - Mitigation: Prompt profile review every 3 months, track question complexity over time, suggest profile updates when mismatch detected

4. **Security Vulnerabilities**
   - Risk: Authentication bugs (session hijacking, password leaks, CSRF attacks)
   - Mitigation: Use well-vetted Better-Auth library, follow OWASP best practices, conduct third-party security audit before launch

### Operational Risks

1. **Email Deliverability Issues**
   - Risk: Verification emails land in spam, users can't verify accounts
   - Mitigation: Configure SPF/DKIM/DMARC records, use reputable email service, provide "Resend verification email" option

2. **User Profile Data Loss**
   - Risk: Database corruption or accidental deletion of user profiles
   - Mitigation: Automated daily backups of Neon database, test backup restoration monthly, implement soft delete with recovery window

3. **Privacy Compliance Burden**
   - Risk: GDPR requests take too much manual effort to fulfill
   - Mitigation: Automate data export and account deletion flows, maintain clear privacy policy, designate data protection officer

---

## Acceptance Checklist

### Authentication Implementation
- [ ] Better-Auth library integrated and configured
- [ ] Signup flow works: email/password → verification email sent
- [ ] Email verification works: click link → email marked verified
- [ ] Signin flow works: correct credentials → session created, redirected
- [ ] Incorrect credentials show appropriate error message
- [ ] Unverified users cannot access personalization (can still read content)
- [ ] Password reset flow works: request reset → email sent → new password set
- [ ] Session tokens are secure (UUIDs or signed JWTs)
- [ ] Passwords are hashed with bcrypt or Argon2
- [ ] Rate limiting prevents brute force attacks (>5 attempts/5min locked)
- [ ] HTTPS enforced on all auth endpoints
- [ ] CSRF protection on all state-changing requests

### User Profile Management
- [ ] Profile setup form appears after email verification
- [ ] All 3 profile fields required: software experience, hardware access, robotics background
- [ ] Profile data persisted to database on submission
- [ ] "Profile Settings" page allows viewing and editing profile
- [ ] Profile updates save correctly and timestamp updated
- [ ] Users see "Update your profile" prompt after 3 months
- [ ] Data export works (JSON file with all user data)
- [ ] Account deletion works (soft delete with 30-day recovery)

### Agent Implementation
- [ ] `UserProfileAgent` implemented with defined input/output schema
- [ ] `UserProfileAgent` generates personalization parameters for all profile combinations (tested with 9 profiles: 3 software × 3 hardware)
- [ ] `UserProfileAgent` handles missing/null profile fields gracefully
- [ ] `UserProfileAgent` resolves contradictory parameters using precedence rules
- [ ] `PersonalizationAgent` implemented with defined input/output schema
- [ ] `PersonalizationAgent` adapts responses based on skip_python_basics parameter (tested)
- [ ] `PersonalizationAgent` adapts responses based on prioritize_simulation parameter (tested)
- [ ] `PersonalizationAgent` adapts responses based on use_industry_terminology parameter (tested)
- [ ] `PersonalizationAgent` completes adaptation in <500ms (p95 latency)

### Chatbot Integration
- [ ] Chatbot detects logged-in vs non-logged-in users
- [ ] For logged-in users, chatbot retrieves profile in <100ms
- [ ] For logged-in users, chatbot invokes UserProfileAgent to get parameters
- [ ] For logged-in users, chatbot invokes PersonalizationAgent to adapt response
- [ ] For non-logged-in users, chatbot shows "Sign in for personalized answers" note
- [ ] Personalization parameters cached (1 hour or until profile update)

### Privacy & Security
- [ ] Data export request fulfilled within 48 hours (tested)
- [ ] Account deletion completes soft delete within 24 hours (tested)
- [ ] Chat logs anonymized when account deleted (tested)
- [ ] Privacy policy published and linked in footer
- [ ] Security audit completed with zero critical vulnerabilities

### Success Criteria Validation
- [ ] Signup + verification completes in <3 minutes (tested with 20 users)
- [ ] Email verification emails arrive within 1 minute (p95)
- [ ] Signin success rate >95% with correct credentials (30-day measurement)
- [ ] >80% of users complete profile setup during onboarding
- [ ] Logged-in users report "matches experience level" in >80% of interactions (survey)
- [ ] Personalization improves satisfaction by >20% (A/B test with 100 users)
- [ ] Profile retrieval <100ms (p95 latency)
- [ ] PersonalizationAgent <500ms (p95 latency)
- [ ] Zero data breaches

---

## Next Steps

1. **Better-Auth Setup**: Install Better-Auth library, configure email service (Resend recommended), set up database schema
2. **Profile Schema Design**: Finalize database table structure for users and profiles
3. **Agent Development**: Implement UserProfileAgent and PersonalizationAgent with defined schemas
4. **Integration Testing**: Test full flow from signup → profile setup → personalized chatbot response
5. **Security Audit**: Conduct security review focusing on authentication flows and data handling
6. **A/B Testing**: Set up experiment to measure personalization impact on user satisfaction
7. **Planning Phase**: Run `/sp.plan` to design authentication architecture and personalization pipeline
8. **Implementation**: Execute tasks with this spec as authoritative reference

---

**End of Specification**
