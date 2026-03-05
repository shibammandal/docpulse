import NextAuth from "next-auth"
import GithubProvider from "next-auth/providers/github"

export const { handlers, auth, signIn, signOut } = NextAuth({
    providers: [
        GithubProvider({
            clientId: process.env.GITHUB_ID ?? "dummy_id_for_dev",
            clientSecret: process.env.GITHUB_SECRET ?? "dummy_secret_for_dev",
            authorization: {
                params: {
                    scope: 'read:user user:email repo metadata:read',
                },
            },
        }),
    ],
    callbacks: {
        async jwt({ token, account, user }) {
            if (account) {
                token.accessToken = account.access_token
                token.githubId = account.providerAccountId
            }
            return token
        },
        async session({ session, token }: any) {
            session.accessToken = token.accessToken
            session.user.githubId = token.githubId
            return session
        }
    }
})
