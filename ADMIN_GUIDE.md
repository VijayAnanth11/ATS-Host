# Admin Guide: How to Review Resumes and Update Applicant Status

This guide explains how recruiters/admins can review resumes and update applicant statuses in the ATS system.

## 📍 Where to Review Resumes and Update Statuses

### **Option 1: From the Dashboard (Recommended for Quick Review)**

1. **Access Dashboard**
   - Login to the system at `/dashboard/`
   - You'll see a table with all applicants

2. **View Resume**
   - In the "Resume" column, click the **"View Resume"** button
   - This opens the PDF in a new tab for review

3. **Review Applicant Details**
   - Click the **"Review"** button in the "Actions" column
   - OR click on the applicant's name
   - This takes you to the detailed applicant page

### **Option 2: From Applicant Detail Page (Full Review)**

1. **Navigate to Applicant Detail Page**
   - From dashboard, click on applicant's name or "Review" button
   - URL: `/dashboard/<applicant-id>/`

2. **Review Resume**
   - In the "Resume" section, you'll see:
     - **"View / Download Resume"** button - Opens PDF in new tab
     - **"Download PDF"** button - Direct download
   - Click either button to review the resume

3. **Update Status**
   - In the right sidebar, find the **"Update Status"** card
   - Two ways to update:
     
     **Method A: Dropdown Selection**
     - Select new status from dropdown
     - Click **"Update Status"** button
     
     **Method B: Quick Action Buttons** (Faster!)
     - Click one of the quick action buttons:
       - **"Mark as Reviewed"** - After reviewing resume
       - **"Shortlist"** - If candidate is promising
       - **"Schedule Interview"** - To move to interview stage
       - **"Reject"** - If not suitable

## 🔄 Status Workflow

The typical workflow follows this progression:

```
New → Reviewed → Shortlisted → Interview → Rejected
```

### Status Meanings:

1. **New** (Blue badge)
   - Default status for all new applications
   - Resume not yet reviewed

2. **Reviewed** (Indigo badge)
   - Resume has been reviewed by recruiter
   - Initial screening completed

3. **Shortlisted** (Green badge)
   - Candidate meets requirements
   - Selected for further consideration

4. **Interview Scheduled** (Amber badge)
   - Interview has been scheduled
   - Candidate is in active hiring process

5. **Rejected** (Red badge)
   - Candidate does not meet requirements
   - Application closed

## 📋 Step-by-Step Workflow Example

### Scenario: Reviewing a New Application

1. **Login** to the dashboard
2. **Filter** by status "New" to see only new applications
3. **Click** on an applicant's name or "Review" button
4. **Review** the applicant information:
   - Check name, email, phone
   - Review applied role and experience
   - Check skills list
   - Read any notes
5. **Review Resume**:
   - Click "View / Download Resume" to open PDF
   - Review resume content
   - Close PDF tab when done
6. **Update Status**:
   - If resume looks good: Click "Mark as Reviewed" or select "Reviewed" from dropdown
   - If excellent candidate: Click "Shortlist"
   - If not suitable: Click "Reject"
7. **Confirmation**: You'll see a success message confirming the status update
8. **Return** to dashboard to continue with next applicant

## 🎯 Quick Tips

### Efficient Review Process:

1. **Use Filters**: Filter by status to focus on "New" applications first
2. **Batch Review**: Review multiple resumes, then update statuses in batch
3. **Quick Actions**: Use the quick action buttons for faster status updates
4. **Search**: Use search to find specific candidates by name, email, or skills

### Resume Review:

- Resumes open in a new tab, so you can keep the detail page open
- PDFs can be downloaded for offline review
- Resume link is also available in the dashboard table for quick access

### Status Updates:

- Status can be changed to any status at any time (not strictly sequential)
- Previous status is shown in the success message
- Current status is displayed prominently at the top of the detail page

## 🔐 Access Requirements

- **Dashboard Access**: Requires admin login (`/admin/login/`)
- **Status Updates**: Only logged-in admins can update statuses
- **Resume Viewing**: Only logged-in admins can view/download resumes

## 📱 Mobile Access

- All features work on mobile devices
- Resume viewing works on mobile browsers
- Status updates can be done from mobile

## ❓ Troubleshooting

**Can't see dashboard?**
- Make sure you're logged in as admin
- Go to `/admin/login/` to login

**Resume won't open?**
- Check if file exists in `media/resumes/` folder
- Verify file is PDF format

**Status not updating?**
- Make sure you clicked "Update Status" button
- Check for success/error messages at top of page
- Refresh page to see updated status

---

**Need Help?** Check the main README.md for setup and deployment instructions.

