import userResolvers from "../modules/user/resolvers";

// Apollo Server accepts an array or a single object for resolvers.
// Export an array to keep each module self-contained.
const resolvers = [userResolvers];

export default resolvers;
