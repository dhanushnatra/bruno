from Server.services.resume import generate_resume



if __name__ == "__main__":
    # Example usage
    from Server.models.build import BuildRequest, PersonalInfo, Education, Experience, Project
    from pathlib import Path

    build_request = BuildRequest(
        personal_info=PersonalInfo(
            name="John Doe",
            role="Software Engineer",
            email="johndoe@gmail.com",
            phone="+1234567890",
        ),
        experiences=[
            Experience(
                company="Tech Corp",
                role="Senior Developer",
                start_date="Jan 2020",
                end_date="Present",
                description="Working on various projects involving web development and cloud computing."
            ),],
        education=[
            Education(
                institution="State University",
                degree="B.Sc. in Computer Science",
                field="Computer Science",
                start_date="2015",
                end_date="2019"
            ),],
        skills=["Python", "JavaScript", "SQL", "AWS"],
        projects=[
            Project(
                title="Personal Portfolio",
                description="A personal website to showcase my projects and skills.",
                link="http://johndoe.com"
            ),],
        achievements=["Employee of the Month - June 2021", "Best Innovation Award - 2020"]
    )
    generate_resume(Path("sample_resume.pdf"), build_request)
